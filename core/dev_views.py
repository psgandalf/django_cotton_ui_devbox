"""Views that only exist in development (routed when DEV_TOOLS is on)."""

import json
from functools import cache
from pathlib import Path

import cotton_icons
from django.core.paginator import Paginator
from django.shortcuts import render

ICON_ROOT = Path(cotton_icons.__file__).parent / 'templates' / 'cotton'

# Component prefix -> label, in the order the tabs are shown.
ICON_SETS = {
    'lucideicon': 'Lucide',
    'heroicon': 'Heroicons',
    'tablericon': 'Tabler',
    'lucidelab': 'Lucide Lab',
}
ICONS_PER_PAGE = 120


@cache
def icon_names(icon_set):
    """All icon names in a set, as used in the tag (hyphenated), without deprecated aliases."""
    folder = ICON_ROOT / icon_set
    names = {path.stem.replace('_', '-') for path in folder.glob('*.html')}
    icon_map = folder / 'icon_map.json'
    if icon_map.exists():
        names -= set(json.loads(icon_map.read_text()).get('aliases', {}))
    return sorted(names)


def icons(request):
    """Browse and search the icons shipped by cotton-icons."""
    icon_set = request.GET.get('set')
    if icon_set not in ICON_SETS:
        icon_set = 'lucideicon'
    query = request.GET.get('q', '').strip().lower()

    names = icon_names(icon_set)
    if query:
        words = query.replace('-', ' ').split()
        names = [name for name in names if all(word in name for word in words)]

    page = Paginator(names, ICONS_PER_PAGE).get_page(request.GET.get('page'))
    context = {
        'icon_sets': ICON_SETS,
        'icon_set': icon_set,
        'query': query,
        'page': page,
        'total': len(names),
    }
    # htmx asks for more results or a new search: send only the grid.
    is_htmx = bool(getattr(request, 'htmx', False))
    template = 'dev/_icon_grid.html' if is_htmx else 'dev/icons.html'
    return render(request, template, context)
