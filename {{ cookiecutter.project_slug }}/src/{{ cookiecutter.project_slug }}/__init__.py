{% import '.cookiecutter_includes/license/__init__.j2' as license_macros with context %}
{{- license_macros.license_header.create(
  cookiecutter.license,
  cookiecutter.copyright,
  cookiecutter.project_slug,
  file_name='__init__.py',
  comment_style='hash') -}}

from collections.abc import Mapping
from email.utils import parseaddr
from importlib.metadata import PackageNotFoundError, metadata
from typing import cast

_metadata: Mapping[str, str] | None
try:
    _metadata = cast(Mapping[str, str], metadata("{{ cookiecutter.project_slug }}"))
except PackageNotFoundError:
    _metadata = None

__version__ = (_metadata.get("Version") if _metadata else None) or {{ cookiecutter.version | tojson }}
__author__ = (
    (_metadata.get("Author") or parseaddr(_metadata.get("Author-email", ""))[0])
    if _metadata
    else None
) or {{ cookiecutter.author | tojson }}
__license__ = (
    (_metadata.get("License-Expression") or _metadata.get("License"))
    if _metadata
    else None
) or {{ cookiecutter.license | tojson }}
__copyright__ = {{ cookiecutter.copyright | tojson }}

__all__ = [
    "__author__",
    "__copyright__",
    "__license__",
    "__version__",
]
