.PHONY: env css css-watch run test lint format

TAILWIND = uv run tailwindcss -i static/css/input.css -o static/css/output.css

# Create a local .env with a fresh SECRET_KEY (never overwrites an existing one).
env:
	@test ! -f .env || (echo ".env already exists"; exit 1)
	@uv run python -c "import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(50), 'DEBUG=True', 'ALLOWED_HOSTS=localhost,127.0.0.1', sep='\n')" > .env
	@echo "Created .env"

css:
	uv run manage.py cotton_ui_sources
	$(TAILWIND) --minify

css-watch:
	uv run manage.py cotton_ui_sources
	$(TAILWIND) --watch

run:
	uv run manage.py runserver

test:
	uv run pytest

lint:
	uv run ruff check .
	uv run ruff format --check .
	uv run python scripts/check_templates.py

format:
	uv run ruff check --fix .
	uv run ruff format .
