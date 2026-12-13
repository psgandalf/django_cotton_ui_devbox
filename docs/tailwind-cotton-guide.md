# Tailwind + Cotton guide for this project

A cheat sheet for building pages here without fighting CSS. Everything in it is
used by a real file in the project, so you can always open the example.

| Want to see… | Open |
|---|---|
| The page layout (header, sidebar, footer) | `templates/layouts/app.html` |
| The sidebar links | `templates/layouts/_sidebar_nav.html` |
| A page that uses the layout | `templates/index.html` |
| A component of our own | `templates/cotton/app/nav_link.html` |
| Every Cotton UI component with content | `/kitchen-sink/` (`templates/dev/kitchen_sink.html`) |
| Every icon, searchable | `/icons/` (`templates/dev/icons.html`) |

## 1. The one rule that bites

Tailwind only generates CSS for classes it finds in the templates. **Keep
`make css-watch` running while you edit.** If a class "does nothing", the CSS
was not rebuilt (or the class name is misspelled).

## 2. Make a new page

1. Create the template and extend the layout:

   ```django
   {% extends "layouts/app.html" %}

   {% block title %}Projects{% endblock %}

   {% block page %}
   <div class="space-y-6">
       <h1 class="text-2xl font-semibold tracking-tight">Projects</h1>
       <c-ui.card title="Hello">Content here.</c-ui.card>
   </div>
   {% endblock page %}
   ```

2. Add a view and a named URL for it (`app/views.py`, `app/urls.py`).
3. Add a sidebar link in `templates/layouts/_sidebar_nav.html`:

   ```django
   <c-app.nav-link url_name="projects">
       <c-lucideicon.folder class="size-4" /> Projects
   </c-app.nav-link>
   ```

   `c-app.nav-link` highlights itself when its `url_name` is the current page.
   The file is included in both the desktop sidebar and the mobile menu.

## 3. How the layout works

Almost all layout is two ideas: **flex** (things in a row or a column) and
**grid** (things in equal columns). The app layout is three nested flex boxes:

```
┌──────────────────────────────────────────┐
│ header (c-ui.navbar, sticky, h-14)       │   outer box:  flex flex-col min-h-screen
├──────────┬───────────────────────────────┤
│ sidebar  │ main                          │   middle row: flex flex-1
│ w-60     │ flex-1 min-w-0                │
│ shrink-0 │                               │
├──────────┴───────────────────────────────┤
│ footer                                   │
└──────────────────────────────────────────┘
```

| Class | What it does here |
|---|---|
| `flex flex-col` | Stack children top to bottom (header, middle, footer). |
| `min-h-screen` | At least as tall as the window, so the footer sits at the bottom. |
| `flex-1` | "Take all the space that is left." On the middle row: height. On `main`: width. |
| `w-60 shrink-0` | Sidebar is 15rem wide and never squeezed. |
| `min-w-0` | Lets `main` shrink so a wide table scrolls instead of breaking the page. |
| `hidden md:block` | Hidden on phones, shown from the `md` breakpoint (768px) up. |
| `sticky top-14` | Sidebar stays in view; `top-14` is the header's height. |
| `mx-auto max-w-5xl` | Centre the content and stop it getting too wide. |

## 4. Recipes

**Stack with even gaps** (the most used pattern):

```html
<div class="space-y-6"> ...children... </div>
```

**Row: things side by side, vertically centred:**

```html
<div class="flex items-center gap-3"> <icon/> <span>Text</span> </div>
```

**Row: title on the left, button on the right:**

```html
<div class="flex items-center justify-between gap-4"> <h1>…</h1> <c-ui.button>…</c-ui.button> </div>
```

**Equal columns that collapse on phones:**

```html
<div class="grid gap-4 sm:grid-cols-3"> <c-ui.card/> <c-ui.card/> <c-ui.card/> </div>
```

**Centre one thing in the middle of a box:**

```html
<div class="flex min-h-64 items-center justify-center"> … </div>
```

**Push one item to the far right of a row:** put `ml-auto` on it.

### The spacing scale

Numbers are quarter-rems: `1` = 4px, `2` = 8px, `4` = 16px, `6` = 24px, `8` = 32px.

- `p-4` padding all sides, `px-4` left+right, `py-2` top+bottom, `pt-2` top only.
- `m-…` is the same for margin. Prefer `gap-…` and `space-y-…` on the parent
  over margins on the children.
- `w-60`, `h-14`, `size-5` (width and height together), `max-w-5xl`, `w-full`.

### Responsive

A prefix means "from this width up": `sm:` 640px, `md:` 768px, `lg:` 1024px.
Write the phone version first, then add prefixes: `grid-cols-1 md:grid-cols-3`.

## 5. Colours: use the kit's tokens

Cotton UI defines theme-aware colours. Use these instead of hard-coded greys
and they follow light/dark mode and the accent colour automatically.

| Class | Use for |
|---|---|
| `text-muted` | Secondary text: descriptions, timestamps. |
| `bg-surface` | Raised areas: sidebar, cards, panels. |
| `bg-[var(--color-bg)]` | The page background. |
| `border-box-border` | Borders on cards, sidebar, footer. |
| `text-accent`, `bg-accent`, `text-accent-foreground` | The brand colour (teal). |
| `rounded-box`, `rounded-control` | Corner radius for boxes / form controls. |
| `text-ink-500`, `bg-ink-100`, … | The neutral grey scale (50–950). |

### Changing colours

All of this goes in `static/css/input.css`, after the two `@import` lines.

**1. The brand colour (accent).** Primary buttons, links, switches, focus rings
and progress bars all use it. Any Tailwind colour works:

```css
:root {
    --color-accent: var(--color-indigo-500);          /* the colour itself */
    --color-accent-content: var(--color-indigo-600);  /* hover / text shade, one step darker */
    --color-accent-foreground: var(--color-white);    /* text on top of the accent */
}
.dark {
    --color-accent: var(--color-indigo-400);
    --color-accent-content: var(--color-indigo-300);
}
```

With a light accent (yellow, lime) set `--color-accent-foreground` to a dark
colour, or button text becomes unreadable.

**2. A custom colour.** Define it in `@theme` and it becomes a normal Tailwind
colour (`bg-brand-500`, `text-brand-600`, …) that you can also use as accent:

```css
@theme {
    --color-brand-500: oklch(62% 0.19 300);
    --color-brand-600: oklch(54% 0.2 300);
}
:root {
    --color-accent: var(--color-brand-500);
    --color-accent-content: var(--color-brand-600);
}
```

Use `@theme` only to *add* colours. To *change* one of the kit's own tokens
(`--color-accent`, `--color-ink-*`, `--radius-box`, …) use `:root` / `.dark`
as above; a `@theme` override of those loses to the kit's value.

**3. The greys.** Components are drawn in the `ink` scale, which defaults to
Tailwind's zinc. Point it at another grey to re-tone everything (do all eleven
steps: 50, 100, 200 … 900, 950):

```css
:root {
    --color-ink-50: var(--color-slate-50);
    --color-ink-100: var(--color-slate-100);
    /* … */
    --color-ink-950: var(--color-slate-950);
}
```

Choices: `slate`, `gray`, `zinc`, `neutral`, `stone`, plus the kit's own
`taupe`, `mauve`, `mist` and `olive`.

**4. One component, one place.** Some components take a colour directly:

```django
<c-ui.badge color="green">Active</c-ui.badge>      {# any Tailwind colour name #}
<c-ui.progress :value="60" color="amber" />
<c-ui.alert variant="warning">…</c-ui.alert>       {# info, success, warning, error #}
<c-ui.button variant="danger">Delete</c-ui.button>
```

To give one area a different accent, set the variable on a wrapper:

```html
<div class="[--color-accent:var(--color-rose-500)]"> …everything in here is rose… </div>
```

The kit's docs also have a visual theme builder (django-cotton.com/ui, "Theme
Builder") for trying colours out before you write them here.

Dark mode: prefix with `dark:`, e.g. `text-ink-900 dark:text-ink-100`. The
tokens above already switch by themselves. The toggle in the header is
`<c-ui.mode-toggle />`.

## 6. Icons

Icons come from the `cotton-icons` package: each icon is a Cotton component.

```django
<c-lucideicon.house class="size-4" />                         {# Lucide: the default choice #}
<c-lucideicon.trash class="size-5 text-red-500" />
<c-lucideicon.check class="size-5" stroke-width="3" />
<c-heroicon.heart variant="solid" class="size-5" />           {# Heroicons: outline, solid, mini, micro #}
<c-tablericon.graph class="size-5" />                         {# Tabler: outline, filled #}
```

- **Find an icon** on the dev page `/icons/`: search, then click an icon to copy
  its tag. The name is used as shown: `layout-dashboard` becomes
  `<c-lucideicon.layout-dashboard />`.
- **Size** with `size-4` (16px, next to text), `size-5` (20px), `size-6` (24px).
- **Colour** with any `text-…` class; icons take the text colour around them.
- **Next to text**: wrap both in `flex items-center gap-2`.

  ```django
  <c-ui.button variant="primary">
      <span class="flex items-center gap-2"><c-lucideicon.plus class="size-4" /> New project</span>
  </c-ui.button>
  ```

- **Icon-only buttons** need a label for screen readers: add `aria-label="Delete"`
  to the button.
- Stick to one set (Lucide) so the icons look consistent.

## 7. Cotton in two minutes

- **Use a component:** `<c-ui.button variant="primary">Save</c-ui.button>`.
  Attributes are props; what is between the tags is the `slot`.
- **Named slots** fill specific spots:

  ```django
  <c-ui.dialog>
      <c-slot name="trigger"><c-ui.button>Open</c-ui.button></c-slot>
      Dialog body
  </c-ui.dialog>
  ```

- **Pass Python values** with a colon: `:value="60"`, `:open="True"`.
- **Write your own:** a file in `templates/cotton/` is a component. The path is
  the name: `templates/cotton/app/nav_link.html` is `<c-app.nav-link>`.

  ```django
  {# templates/cotton/app/stat.html  →  <c-app.stat label="Projects" value="12" /> #}
  <c-vars label="" value="" />
  <c-ui.card padding="sm">
      <p class="text-sm text-muted">{{ label }}</p>
      <p class="text-xl font-semibold">{{ value }}</p>
  </c-ui.card>
  ```

  `<c-vars>` declares the props and their defaults. `{{ slot }}` is the content
  between the tags, `{{ attrs }}` is every other attribute that was passed.

- **Gotcha:** never write a `<c-…>` tag inside an HTML comment (`<!-- -->`).
  Cotton still compiles it and the page breaks. Use `{# … #}` or
  `{% comment %}` for notes that mention components.

## 8. When something looks wrong

1. Is `make css-watch` running? Hard-refresh the browser (Ctrl+Shift+R).
2. Right-click → Inspect: is the class on the element, and does it have a CSS
   rule? No rule means Tailwind did not see the class.
3. Things overlap or will not sit side by side: check the **parent** has `flex`
   or `grid`. Layout classes go on the parent, not the children.
4. Compare with the working example on `/kitchen-sink/`.
