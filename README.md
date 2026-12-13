# cottonui-2027

A Django starter project built on [Django Cotton](https://django-cotton.com/) and
the [Cotton UI](https://django-cotton.com/ui) component kit, styled with Tailwind CSS.

## What's in it

- **Django 6** on Python 3.14, dependencies managed with [uv](https://docs.astral.sh/uv/)
- **Cotton UI** components, with a Tailwind build through `pytailwindcss` (no Node needed)
- **Alpine.js** for the interactive components and **htmx** (via `django-htmx`)
- **Icons** from `cotton-icons` (Lucide, Heroicons, Tabler)
- An **app layout** with header, sidebar and footer
- A **custom user model** (`accounts.User`)
- Settings read from the environment (`django-environ`)
- Dev tooling: debug toolbar, browser reload, pytest, ruff

## Getting started

```sh
uv sync              # install dependencies
make env             # create .env with a fresh SECRET_KEY
uv run manage.py migrate
make css             # build static/css/output.css
make run             # http://localhost:8000
```

While developing, keep the CSS build running in a second terminal:

```sh
make css-watch
```

Tailwind only generates the classes it finds in the templates, so a class that
"does nothing" usually means the CSS was not rebuilt.

## Make targets

| Target | Does |
|---|---|
| `make env` | Create `.env` (never overwrites an existing one) |
| `make css` | Regenerate the Cotton UI sources and build minified CSS |
| `make css-watch` | Same, rebuilding on every change |
| `make run` | Start the dev server |
| `make test` | Run the tests with pytest |
| `make lint` | Check with ruff (lint and formatting) |
| `make format` | Apply ruff fixes and formatting |

## Environment variables

Set in `.env` (see `make env`):

| Variable | Purpose |
|---|---|
| `SECRET_KEY` | Django secret key. Required. |
| `DEBUG` | `True` in development. Defaults to off. |
| `ALLOWED_HOSTS` | Comma-separated host names. |

## Dev-only pages

Available when `DEBUG=True`:

| URL | Shows |
|---|---|
| `/kitchen-sink/` | The main Cotton UI components with real content |
| `/icons/` | Every icon, searchable; click one to copy its tag |

The debug toolbar and browser reload are also only active in development.

## Project layout

```
core/            settings, URLs, dev-only views
app/             the main app (home page)
accounts/        custom user model
templates/
  _base.html     HTML skeleton: CSS, htmx, Alpine
  layouts/       app layout and sidebar links
  cotton/        our own Cotton components
  dev/           kitchen sink and icon browser
static/css/      input.css (Tailwind entry, theme colours); output.css is built
docs/            guides
```

## Working with the UI

[docs/tailwind-cotton-guide.md](docs/tailwind-cotton-guide.md) explains how to add
a page, how the layout works, common Tailwind recipes, changing colours, icons
and writing your own Cotton components.
