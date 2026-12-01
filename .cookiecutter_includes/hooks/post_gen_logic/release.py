# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Reconcile newly generated documentation with the shared release verifier."""

import ast
import json
import re
import tomllib
from pathlib import Path


def literal_selector(text: str, pattern: str, version: str) -> str:
    """Require exactly one supported version declaration."""
    matches = re.findall(pattern, text, re.MULTILINE)
    if len(matches) != 1 or matches[0] != version:
        raise ValueError("Missing or inconsistent generated documentation version")
    return version


def normalize_sphinx(text: str, version: str) -> str:
    """Convert the known generated metadata form to a literal release.

    Never execute a Sphinx configuration to retrieve its version.
    """
    literal = f'release = "{version}"'
    if text.splitlines().count(literal) == 1:
        return text
    if text.splitlines().count('release = metadata["version"]') != 1:
        raise ValueError("Unsupported generated Sphinx release declaration")
    nodes = [
        node
        for node in ast.parse(text).body
        if isinstance(node, ast.Assign)
        and len(node.targets) == 1
        and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id == "metadata"
    ]
    if len(nodes) != 1:
        raise ValueError("Ambiguous generated Sphinx metadata")
    node = nodes[0]
    value = node.value
    # Match only the nested JSON literal representation emitted by Sphinx
    # Cookiecutter; do not evaluate arbitrary Python expressions.
    for _ in range(2):
        if (
            not isinstance(value, ast.Call)
            or ast.unparse(value.func) != "json.loads"
            or len(value.args) != 1
            or value.keywords
        ):
            raise ValueError("Unsupported generated Sphinx metadata")
        value = value.args[0]
    if not isinstance(value, ast.Constant) or not isinstance(value.value, str):
        raise ValueError("Generated Sphinx metadata must be literal")
    metadata = json.loads(json.loads(value.value))
    if not isinstance(metadata, dict) or metadata.pop("version", None) != version:
        raise ValueError("Generated Sphinx metadata version mismatch")
    lines = text.splitlines(keepends=True)
    if node.end_lineno != node.lineno:
        raise ValueError("Unsupported multiline Sphinx metadata")
    lines[node.lineno - 1] = (
        f"metadata = json.loads({json.dumps(json.dumps(metadata))})  # fmt: skip\n"
    )
    return "".join(lines).replace('release = metadata["version"]', literal, 1)


def configure_documentation_versions(root: Path, version: str) -> None:
    """Add exact bump selectors only for documentation actually generated."""
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", version):
        raise ValueError("Expected a stable project version")
    config = root / "pyproject.toml"
    text = config.read_text()
    configured = tomllib.loads(text)["tool"]["bumpversion"]["files"]
    existing = {item["filename"] for item in configured}
    updates: dict[str, tuple[str, str]] = {}
    makefile = root / "docs/jekyll/Makefile"
    if makefile.is_file():
        content = makefile.read_text()
        if not re.search(r"^VERSION\s*[:?+!]?=", content, re.MULTILINE):
            content = f'VERSION := "{version}"\n\n' + content
        literal_selector(content, r'^VERSION\s*:=\s*"([0-9.]+)"\s*$', version)
        updates["docs/jekyll/Makefile"] = (content, 'VERSION := "{current_version}"')
    yaml = root / "docs/jekyll/_config.yml"
    if yaml.is_file():
        content = yaml.read_text()
        literal_selector(content, r"""^version:\s*["']?([0-9.]+)["']?\s*$""", version)
        content = re.sub(
            r"""^version:\s*["']?[0-9.]+["']?[ \t]*$""",
            f'version: "{version}"',
            content,
            flags=re.MULTILINE,
        )
        updates["docs/jekyll/_config.yml"] = (content, 'version: "{current_version}"')
    sphinx = root / "docs/sphinx/conf.py"
    if sphinx.is_file():
        updates["docs/sphinx/conf.py"] = (
            normalize_sphinx(sphinx.read_text(), version),
            'release = "{current_version}"',
        )
    selectors = []
    for name, (content, search) in updates.items():
        if content.count(search.format(current_version=version)) != 1:
            raise ValueError(f"Ambiguous documentation version selector: {name}")
        if name not in existing:
            selectors.append(
                f'[[tool.bumpversion.files]]\nfilename = "{name}"\n'
                f"search = '{search}'\n"
                f"replace = '{search.replace('{current_version}', '{new_version}')}'\n"
            )
    marker = "# ====================================\n# Codespell Configuration:"
    if text.count(marker) != 1:
        raise ValueError("Generated bump configuration boundary missing")
    updated = text.replace(marker, "".join(selectors) + marker, 1)
    tomllib.loads(updated)
    for name, (content, _) in updates.items():
        (root / name).write_text(content)
    config.write_text(updated)
