from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('ads.api.urls')),
    path('', include('ads.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    # TODO: (SEC-15) В продакшне нет раздачи media — нужно настроить nginx/CDN. Но если DEBUG случайно окажется True (SEC-2), media раздаётся без каких-либо проверок доступа — любой файл доступен по прямой ссылке
