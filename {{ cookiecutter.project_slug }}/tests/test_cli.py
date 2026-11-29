{% import '.cookiecutter_includes/license/__init__.j2' as license_macros with context %}
{{- license_macros.license_header.create(
  cookiecutter.license,
  cookiecutter.copyright,
  cookiecutter.project_slug,
  file_name='test.py',
  comment_style='hash') -}}

import logging
from pathlib import Path

import pytest
from nutrimatic.models import CLIConfig
from typer.testing import CliRunner

import {{ cookiecutter.project_slug }} as package
from {{ cookiecutter.project_slug }}.cli.main import app
from {{ cookiecutter.project_slug }}.cli.options.verbose import verbose_mode


def test_package_version() -> None:
    """CLI metadata reflects the generated distribution."""
    result = CliRunner().invoke(app, ["--version"])
    assert result.exit_code == 0, result.output
    assert package.__version__ in result.output
    assert package.__author__ in result.output
    assert package.__license__ in result.output
    assert package.__license__ == {{ cookiecutter.license | tojson }}


def test_verbose_configuration(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Verbose mode copies the configuration rather than mutating the singleton."""
    cfg = CLIConfig(log_file=tmp_path / "test.log", verbose=False)
    monkeypatch.setattr(
        "{{ cookiecutter.project_slug }}.cli.options.verbose.setup_logging",
        lambda config: logging.getLogger(__name__),
    )
    result = verbose_mode(cfg, True)
    assert result["cfg"].verbose is True
    assert cfg.verbose is False
