from django.template.loader import render_to_string
from django.urls import reverse


def test_index_renders(client):
    response = client.get(reverse('index'))

    html = response.content.decode()
    assert response.status_code == 200
    # App layout: header brand, sidebar nav and footer around the page content.
    assert 'data-navlist' in html
    assert '<footer' in html
    assert 'New project' in html
    # The sidebar link for the page being shown is marked as current.
    assert 'aria-current="page"' in html


def test_kitchen_sink_template_renders(rf):
    # The URL only exists with DEV_TOOLS on, so render the template directly.
    html = render_to_string('dev/kitchen_sink.html', request=rf.get('/kitchen-sink/'))

    assert 'Kitchen sink' in html
    assert 'Open dialog' in html
    assert 'role="alert"' in html


def test_icon_browser_lists_and_searches(rf):
    # The URL only exists with DEV_TOOLS on, so call the view directly.
    from core.dev_views import icon_names, icons

    assert 'house' in icon_names('lucideicon')
    assert 'trash-2' not in icon_names('lucideicon')  # deprecated alias of trash

    html = icons(rf.get('/icons/', {'q': 'arrow left'})).content.decode()
    assert 'c-lucideicon.arrow-left ' in html
    assert 'c-lucideicon.house ' not in html
    assert html.count('<svg') > 5

    html = icons(rf.get('/icons/', {'set': 'heroicon', 'q': 'zzzz'})).content.decode()
    assert 'No icons match' in html
