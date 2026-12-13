"""Check that templates use the UI kit instead of hand-written markup.

Run with `make lint` (or `uv run python scripts/check_templates.py`).

Rules, applied to every .html file under templates/ except templates/cotton/
(our own components are where wrapping a raw element is legitimate):

- no raw <button>, <select>, <textarea>, <table> or visible <input>:
  use the <c-ui.*> component
- no inline <svg>: use an icon component such as <c-lucideicon.name />
- no hard-coded hex colours in Tailwind classes or style attributes:
  use the kit's colour tokens

To allow one deliberate exception, put a Django comment containing
"ui-check: allow" (and the reason) on the same line or the line above.
"""

import re
import sys
from pathlib import Path

TEMPLATE_DIR = Path(__file__).resolve().parent.parent / 'templates'
EXEMPT_DIRS = ('cotton',)
ALLOW_MARKER = 'ui-check: allow'

RAW_ELEMENTS = {
    'button': '<c-ui.button>',
    'select': '<c-ui.select>',
    'textarea': '<c-ui.textarea>',
    'table': '<c-ui.table>',
}

RULES = [
    *(
        (re.compile(rf'<{tag}\b', re.I), f'raw <{tag}>: use {component}')
        for tag, component in RAW_ELEMENTS.items()
    ),
    (
        re.compile(r'<input\b(?![^>]*type=["\']hidden["\'])', re.I),
        'raw <input>: use <c-ui.input>, <c-ui.checkbox>, <c-ui.switch> or <c-ui.radio>',
    ),
    (
        re.compile(r'<svg\b', re.I),
        'inline <svg>: use an icon component, e.g. <c-lucideicon.name />',
    ),
    (
        re.compile(r'\[#[0-9a-f]{3,8}\]', re.I),
        'hex colour in a class: use a colour token, e.g. text-accent or bg-ink-100',
    ),
    (
        re.compile(r'style=["\'][^"\']*#[0-9a-f]{3,8}\b', re.I),
        'hex colour in a style attribute: use a colour token class',
    ),
]

BLOCK_COMMENT = re.compile(r'{%\s*comment\s*%}.*?{%\s*endcomment\s*%}', re.S)
LINE_COMMENT = re.compile(r'{#.*?#}')


def _blank(match):
    """Replace a comment with spaces, keeping newlines so line numbers stay right."""
    return re.sub(r'[^\n]', ' ', match.group(0))


def find_violations(text):
    """Return (line_number, message) for every rule broken in a template's text."""
    lines = text.splitlines()
    allowed = {i for i, line in enumerate(lines) if ALLOW_MARKER in line}
    code = LINE_COMMENT.sub(_blank, BLOCK_COMMENT.sub(_blank, text)).splitlines()

    violations = []
    for i, line in enumerate(code):
        if i in allowed or i - 1 in allowed:
            continue
        for pattern, message in RULES:
            if pattern.search(line):
                violations.append((i + 1, message))
    return violations


def check_templates(template_dir=TEMPLATE_DIR):
    """Return 'path:line: message' strings for every violation under template_dir."""
    problems = []
    for path in sorted(template_dir.rglob('*.html')):
        relative = path.relative_to(template_dir)
        if relative.parts[0] in EXEMPT_DIRS:
            continue
        for line_number, message in find_violations(path.read_text()):
            problems.append(f'{template_dir.name}/{relative}:{line_number}: {message}')
    return problems


def main():
    problems = check_templates()
    for problem in problems:
        print(problem)
    if problems:
        print(f'\n{len(problems)} template problem(s). Rules: top of {Path(__file__).name}.')
        return 1
    print('Templates OK')
    return 0


if __name__ == '__main__':
    sys.exit(main())
