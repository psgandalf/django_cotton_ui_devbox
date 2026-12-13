from scripts.check_templates import check_templates, find_violations


def messages(text):
    return [message for _, message in find_violations(text)]


def test_project_templates_follow_the_ui_rules():
    assert check_templates() == []


def test_raw_elements_are_reported_with_their_line():
    text = '<div>\n  <button class="x">Save</button>\n</div>'

    assert find_violations(text) == [(2, 'raw <button>: use <c-ui.button>')]


def test_kit_components_and_hidden_inputs_pass():
    text = (
        '<c-ui.button variant="primary">Save</c-ui.button>\n'
        '<c-ui.input name="email" />\n'
        '<input type="hidden" name="set" value="x">\n'
        '<c-lucideicon.house class="size-4" />\n'
        '<a href="#add" class="text-accent">Add</a>'
    )

    assert find_violations(text) == []


def test_visible_input_inline_svg_and_hex_colours_are_reported():
    assert 'raw <input>' in messages('<input type="text" name="q">')[0]
    assert 'inline <svg>' in messages('<svg viewBox="0 0 24 24"></svg>')[0]
    assert 'hex colour in a class' in messages('<p class="text-[#ff0000]">x</p>')[0]
    assert 'hex colour in a style' in messages('<p style="color: #f00">x</p>')[0]


def test_comments_are_ignored():
    text = '{# a <button> in a note #}\n{% comment %}\n<svg>\n{% endcomment %}\n<p>ok</p>'

    assert find_violations(text) == []


def test_allow_marker_covers_its_own_line_and_the_next():
    text = (
        '{# ui-check: allow, custom tile #}\n'
        '<button type="button">tile</button>\n'
        '<button type="button">not allowed</button>'
    )

    assert [line for line, _ in find_violations(text)] == [3]
