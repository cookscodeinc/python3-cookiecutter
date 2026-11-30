# SPDX-FileCopyrightText: Copyright (c) 2026, Jared W. Cook
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Verify Python-specific scaffolding and shared registry contracts."""

import hashlib
import subprocess
import tomllib
from pathlib import Path

import pytest
import yaml
from cookiecutter.main import cookiecutter

ROOT = Path(__file__).resolve().parents[1]


@pytest.mark.parametrize("docs", [True, False])
def test_generated_python_project(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, docs: bool
) -> None:
    """Preserve metadata, entry points, documentation selection and contribution policy."""
    monkeypatch.setenv("CI", "true")
    project = Path(
        cookiecutter(
            str(ROOT),
            no_input=True,
            output_dir=str(tmp_path),
            extra_context={
                "project_name": "Example Tool",
                "description": 'A "quoted" Python project',
                "github_org": "example-org",
                "version": "2.1.0",
                "contribution_model": "CLA" if docs else "DCO",
                "python_version": "3.11",
                "add_github_docs": docs,
                "add_sphinx_docs": docs,
            },
        )
    )
    assert project.name == "example_tool"
    config = tomllib.loads((project / "pyproject.toml").read_text())
    assert config["project"]["description"] == 'A "quoted" Python project'
    assert config["project"]["version"] == "2.1.0"
    assert config["project"]["requires-python"] == ">=3.11"
    assert config["project"]["license-files"] == ["LICENSE.md"]
    assert config["project"]["scripts"]["example_tool"] == "example_tool.cli.main:app"
    assert (
        config["project"]["urls"]["Repository"]
        == "https://github.com/example-org/example_tool"
    )
    assert (project / "README.md").exists()
    assert (project / "tests/test_cli.py").exists()
    assert (project / "src/example_tool/__main__.py").exists()
    docker = (project / "Dockerfile").read_text()
    assert 'CMD ["python", "-m", "example_tool"]' in docker
    assert "FROM python:3.11-slim" in docker
    makefile = (project / "Makefile").read_text()
    assert "install: python-install" in makefile
    assert "jinja2-lint-check: jinja-lint-check" in makefile
    assert (
        "jekyll-build: sphinx" in makefile if docs else "jekyll-build:" not in makefile
    )
    assert (project / ".github/workflows/jekyll-gh-pages.yml").exists() is docs
    if docs:
        agreement = (project / "cla/v2/agreement.md").read_bytes()
        digest = hashlib.sha1(
            f"blob {len(agreement)}\0".encode() + agreement, usedforsecurity=False
        ).hexdigest()
        workflow = (project / ".github/workflows/cla.yml").read_text()
        assert digest in workflow
        assert "CLA_AGREEMENT_BLOB_SHA" not in workflow
        workflow = yaml.safe_load(workflow)
        job = workflow["jobs"]["CLAAssistant"]
        assert job["timeout-minutes"] == 5
        steps = job["steps"]
        assert (
            steps[0]["env"]["AGREEMENT_BRANCH"]
            == "${{ github.event.repository.default_branch }}"
        )
        assert steps[-1]["with"]["path-to-document"] == (
            "https://github.com/${{ github.repository }}/blob/"
            "${{ github.event.repository.default_branch }}/cla/v2/agreement.md"
        )
        assert "myst-parser>=4.0" in config["project"]["optional-dependencies"]["docs"]
    else:
        assert not (project / "cla").exists()
        assert (project / ".github/workflows/dco.yml").is_file()
        assert not config["project"]["optional-dependencies"]["docs"]
    result = subprocess.run(
        ["make", "-n", "run", "ARGS=--version"],
        cwd=project,
        check=True,
        capture_output=True,
        text=True,
    )
    assert "-m example_tool --version" in result.stdout
    assert "overriding recipe" not in result.stderr


def test_unsupported_python_version(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Reject the obsolete Python 3.10 choice before generation."""
    monkeypatch.setenv("CI", "true")
    with pytest.raises(ValueError, match=r"3\.10"):
        cookiecutter(
            str(ROOT),
            no_input=True,
            output_dir=str(tmp_path),
            extra_context={"python_version": "3.10"},
        )
