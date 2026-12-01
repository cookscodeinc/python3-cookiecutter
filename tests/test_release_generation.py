# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Test generated Python package and version preparation without publishing."""

import importlib
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest
from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / ".cookiecutter_includes/hooks"))
documentation: Any = importlib.import_module("post_gen_logic.release")
VERSION = "2.1.0"


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def generated(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setenv("CI", "true")
    return Path(
        cookiecutter(
            str(ROOT),
            no_input=True,
            output_dir=str(tmp_path),
            extra_context={
                "project_name": "Release Smoke",
                "version": VERSION,
                "add_github_docs": False,
                "add_sphinx_docs": False,
            },
        )
    )


def add_docs(root: Path) -> None:
    jekyll = root / "docs/jekyll"
    jekyll.mkdir(parents=True)
    (jekyll / "Makefile").write_text("all:\n\ttrue\n")
    (jekyll / "_config.yml").write_text(f'version: "{VERSION}"\n')
    sphinx = root / "docs/sphinx"
    sphinx.mkdir(parents=True)
    metadata = json.dumps(
        json.dumps({"project_name": "Release Smoke", "version": VERSION})
    )
    (sphinx / "conf.py").write_text(
        "import json\n"
        f"metadata = json.loads(json.loads({metadata!r}))  # fmt: skip\n"
        'release = metadata["version"]\n'
    )


def commit(root: Path) -> str:
    git(root, "init", "-b", "feat-001")
    git(root, "config", "user.name", "Synthetic Test")
    git(root, "config", "user.email", "test@example.invalid")
    git(root, "add", "-A")
    git(root, "commit", "-m", "chore: synthetic published baseline")
    return git(root, "rev-parse", "HEAD")


def run(root: Path, *args: str) -> None:
    subprocess.run(list(args), cwd=root, check=True)


@pytest.mark.parametrize("docs", [False, True])
def test_generated_version_patch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, docs: bool
) -> None:
    root = generated(tmp_path, monkeypatch)
    if docs:
        add_docs(root)
        documentation.configure_documentation_versions(root, VERSION)
        # Idempotence is important if the hook is invoked again.
        before = (root / "pyproject.toml").read_bytes()
        documentation.configure_documentation_versions(root, VERSION)
        assert (root / "pyproject.toml").read_bytes() == before
    baseline = commit(root)
    git(root, "commit", "--allow-empty", "-m", "fix: synthetic package fix")
    head = git(root, "rev-parse", "HEAD")
    out = tmp_path / "prepared"
    run(
        root,
        sys.executable,
        "scripts/release_prepare.py",
        "--baseline",
        baseline,
        "--published-version",
        VERSION,
        "--current-version",
        VERSION,
        "--output",
        str(out),
    )
    plan = json.loads((out / "plan.json").read_text())
    assert plan["proposed_version"] == "2.1.1"
    assert git(root, "rev-parse", "HEAD") == head
    assert not git(root, "status", "--porcelain")
    git(root, "apply", str(out / "version.patch"))
    expected = {"Makefile", "pyproject.toml", "docs/cookiecutter_input.json"}
    if docs:
        expected.update(
            {"docs/jekyll/Makefile", "docs/jekyll/_config.yml", "docs/sphinx/conf.py"}
        )
    assert set(git(root, "diff", "--name-only").splitlines()) == expected
    assert not git(root, "tag", "--list")


def test_generated_package_candidate(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    root = generated(tmp_path, monkeypatch)
    head = commit(root)
    out = tmp_path / "candidate"
    run(
        root,
        sys.executable,
        "scripts/build_candidate.py",
        "--current-version",
        VERSION,
        "--target",
        head,
        "--output",
        str(out),
    )
    manifest = json.loads((out / "release.json").read_text())
    assert manifest["commit"] == head
    assert manifest["version"] == VERSION
    assert {asset["name"] for asset in manifest["assets"]} == {
        "release_smoke-2.1.0-py3-none-any.whl",
        "release_smoke-2.1.0.tar.gz",
    }
    run(out, "sha256sum", "-c", "SHA256SUMS")
    assert not git(root, "status", "--porcelain")
    assert not git(root, "tag", "--list")
    for target in (
        "publish",
        "publish-test",
        "git-release",
        "git-tag",
        "git-push",
        "github-release",
        "twine-test",
        "twine-publish",
        "bumpversion-patch",
        "bumpversion-minor",
        "bumpversion-major",
        "bump-version-patch",
    ):
        result = subprocess.run(
            ["make", target], cwd=root, capture_output=True, text=True, check=False
        )
        assert result.returncode != 0
        assert "Direct publication and version changes are disabled" in result.stdout


def test_reject_nonliteral_documentation() -> None:
    with pytest.raises(ValueError, match="Unsupported generated Sphinx"):
        documentation.normalize_sphinx("release = read_version()\n", VERSION)
