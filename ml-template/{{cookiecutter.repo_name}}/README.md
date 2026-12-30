# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

Dibuat oleh {{ cookiecutter.author }}.

## Melatih model

    uv run python -m {{ cookiecutter.project_slug }}.train
{% if cookiecutter.pakai_notebook %}

## Notebook

    uv run jupyter lab
{% endif %}