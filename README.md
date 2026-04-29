# build-quest

## Requirements

- Python 3.13 or newer (`pyproject.toml` uses `>=3.13`)
- [uv](https://docs.astral.sh/uv/) for dependency management

## Start the project

From the project root, run:

```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

Then open http://127.0.0.1:8000 in your browser.

## Useful commands

```bash
uv run python manage.py check
uv run python manage.py createsuperuser
```

