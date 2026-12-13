from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls')),
]

if settings.DEV_TOOLS:
    from debug_toolbar.toolbar import debug_toolbar_urls

    urlpatterns += [
        path('__reload__/', include('django_browser_reload.urls')),
        path('', include('django_cotton_gallery.urls')),
        *debug_toolbar_urls(),
    ]
