from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')),
]

if settings.DEV_TOOLS:
    from debug_toolbar.toolbar import debug_toolbar_urls
    from django.views.generic import TemplateView

    from . import dev_views

    urlpatterns += [
        path('icons/', dev_views.icons, name='icons'),
        path(
            'kitchen-sink/',
            TemplateView.as_view(template_name='dev/kitchen_sink.html'),
            name='kitchen-sink',
        ),
        path('__reload__/', include('django_browser_reload.urls')),
        *debug_toolbar_urls(),
    ]
