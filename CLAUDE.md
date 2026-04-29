# Project Instructions for build-quest

## Stack
- **Language**: Python 3.13+
- **Framework**: Django 6.x
- **Package manager**: `uv` — always use `uv run` and `uv add` instead of `pip`
- **Database**: SQLite (development)

## Project structure
```
src/              ← Django project config package (settings, urls, wsgi, asgi)
src/apps/         ← All Django apps live here
src/apps/users/
src/apps/questions/
src/apps/languages/
```

## Code conventions

### Apps
- All new Django apps go inside `src/apps/<app_name>/`
- Register apps in `INSTALLED_APPS` using the full `AppConfig` path:
  `'src.apps.<app_name>.apps.<AppName>Config'`
- Each app gets its own `urls.py` with `app_name = '<app_name>'`
- Include app URLs in `src/urls.py` under a matching prefix: `path('<app_name>/', include('src.apps.<app_name>.urls'))`

### Models
- Always set `default_auto_field = 'django.db.models.BigAutoField'` in `AppConfig`
- Use explicit `verbose_name` and `verbose_name_plural` on every model
- Add `__str__` to every model

### Imports
- Always use full dotted import paths: `from src.apps.users.models import User`
- Never use relative imports across apps

### Views
- Prefer class-based views (CBVs)
- Keep views thin — move business logic to a `services.py` module inside the app

### URLs
- Use named URLs (`name=`) on every `path()`
- Always namespace URLs via `app_name`

### Migrations
- Run `uv run python manage.py makemigrations` after every model change
- Never edit migration files manually unless absolutely necessary

## Running the project
```bash
uv sync
uv run python manage.py migrate
uv run python manage.py runserver
```

