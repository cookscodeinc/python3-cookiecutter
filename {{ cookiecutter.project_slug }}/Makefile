{%- from '.cookiecutter_includes/registry/_config.j2' import ns with context -%}
{%- import '.cookiecutter_includes/registry/engines/python/application.j2' as application with context -%}
{%- import '.cookiecutter_includes/makefile/__init__.j2' as makefile_macros with context -%}
{%- do application.configure(ns) -%}
{{- makefile_macros.makefile.create(ns) }}
{{ application.actions() -}}
