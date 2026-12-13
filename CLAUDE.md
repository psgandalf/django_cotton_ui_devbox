# CLAUDE.md

Django 6 project using Django Cotton, the Cotton UI component kit, Tailwind CSS 4
(built with `pytailwindcss`, no Node), Alpine.js and htmx. Managed with `uv`.

## Commands

```sh
make run          # dev server
make css          # build static/css/output.css (css-watch to rebuild on change)
make test         # pytest
make lint         # ruff + template UI check
make format       # ruff fixes and formatting
```

Run Python through `uv run`. After changing templates, run `make css` and `make lint`.

## UI rules

`scripts/check_templates.py` (part of `make lint` and `make test`) fails on raw
form elements, raw tables, inline SVG and hex colours. The rest is on you.

- Build UI from Cotton UI components (`<c-ui.*>`). Do not hand-write a button,
  input, select, textarea, table, card, dialog, dropdown, tabs, alert or badge.
- Icons come only from `cotton-icons`, Lucide set:
  `<c-lucideicon.name class="size-4" />`. No inline `<svg>`, no other icon library.
- Pages extend `layouts/app.html` and fill `{% block page %}`. Add a sidebar
  link in `templates/layouts/_sidebar_nav.html` with `<c-app.nav-link url_name="...">`.
- Colours: use the kit's tokens (`text-muted`, `bg-surface`, `border-box-border`,
  `text-accent`, `bg-accent`, the `ink-*` scale). No hex colours. Theme colours
  are changed only in `static/css/input.css`, with `:root` / `.dark`.
- Tailwind utilities are for layout and spacing (flex, grid, gap, padding,
  width). No DaisyUI, no Bootstrap, no custom CSS files.
- Repeated markup becomes a component in `templates/cotton/`
  (`templates/cotton/app/stat.html` is `<c-app.stat>`).
- If no component fits, stop and ask before writing custom markup. A deliberate
  exception is marked with a `ui-check: allow` comment and its reason.

Before writing templates, read:

- `docs/tailwind-cotton-guide.md`: layout, recipes, colours, icons, own components
- `templates/dev/kitchen_sink.html`: working usage of the main components
- A component's props: its `<c-vars>` in
  `.venv/lib/python*/site-packages/django_cotton_ui/templates/cotton/ui/`
- Icon names: files in `.venv/lib/python*/site-packages/cotton_icons/templates/cotton/lucideicon/`
  (file `layout_dashboard.html` is `<c-lucideicon.layout-dashboard />`)

## Gotchas

- Never write a `<c-...>` tag inside an HTML comment (`<!-- -->`): Cotton still
  compiles it and the page fails. Use `{# #}` or `{% comment %}`.
- Tailwind only generates classes it finds in templates. A class that does
  nothing means the CSS was not rebuilt, or the name is wrong.
- Child components need their parent: `ui.dialog.title` inside `ui.dialog`,
  `ui.accordion.item` inside `ui.accordion`, `ui.checkbox` inside `ui.checkbox.group`.
- Pass Python values with a colon: `:value="60"`, `:open="True"`.

## Project conventions

- Settings come from the environment (`.env`, read by `django-environ`). Never
  read or edit `.env`; document new variables in `.env.example` and the README.
- Dev-only apps, routes and views go behind `DEV_TOOLS` in `core/settings.py`
  and `core/urls.py`; they must not be imported when `DEBUG` is off.
- The user model is `accounts.User`: use `settings.AUTH_USER_MODEL` in foreign
  keys and `get_user_model()` elsewhere.
- Python style is ruff's, with single quotes and 100-character lines.
- htmx: views return a fragment when `request.htmx` is set (see `core/dev_views.py`).
