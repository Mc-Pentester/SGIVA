"""
URL configuration for SGIVA project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/', include('apps.users.urls')),
    path('api/hr/', include('apps.hr.urls')),
    path('api/agriculture/', include('apps.agriculture.urls')),
    path('api/infrastructure/', include('apps.infrastructure.urls')),
    path('api/finance/', include('apps.finance.urls')),
    path('api/transparency/', include('apps.transparency.urls')),
    path('api/messaging/', include('apps.messaging.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
