{% import '.cookiecutter_includes/license/__init__.j2' as license_macros with context %}
{{- license_macros.license_header.create(
  cookiecutter.license,
  cookiecutter.copyright,
  cookiecutter.project_slug,
  file_name='main.py',
  comment_style='hash') -}}

import typer
from nutrimatic.models import CLIConfig

from .options import verbose_mode, version_mode

app = typer.Typer(help={{ (cookiecutter.project_slug ~ ": " ~ cookiecutter.description) | tojson }})


@app.callback(invoke_without_command=True)
def main(
    ctx: typer.Context,
    verbose: bool = typer.Option(
        False, "--verbose", "-v", help="Enable verbose logging."
    ),
    version: bool = typer.Option(
        False,
        "--version",
        "-V",
        callback=version_mode,
        is_eager=True,
        help="Show the {{ cookiecutter.project_slug }} version.",
    ),
) -> None:
    """
    Main CLI entrypoint for {{ cookiecutter.project_slug }} Cookiecutter utilities:
    Initialize configuration and logging for all subcommands.
    """
    # Load configuration only for actual command execution.
    from nutrimatic.core.config import ensure_config  # noqa: PLC0415

    cfg: CLIConfig = ensure_config()

    # Attach shared objects to context
    ctx.obj = verbose_mode(cfg, verbose)


# -----------------------------
# Register commands
# -----------------------------
# {{ cookiecutter.project_slug }} commands:
# -----------------------------


# -----------------------------
# Entry point
# -----------------------------
if __name__ == "__main__":
    app()
