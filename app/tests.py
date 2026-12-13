from django.template.loader import render_to_string
from django.urls import reverse


def test_index_renders(client):
    response = client.get(reverse('index'))

    assert response.status_code == 200
    assert b'Primary Button' in response.content


def test_kitchen_sink_template_renders(rf):
    # The URL only exists with DEV_TOOLS on, so render the template directly.
    html = render_to_string('dev/kitchen_sink.html', request=rf.get('/kitchen-sink/'))

    assert 'Kitchen sink' in html
    assert 'Open dialog' in html
    assert 'role="alert"' in html
