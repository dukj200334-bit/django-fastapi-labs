from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Маршруты приложения log (главная страница + тестовая страница логирования)
    path('', include('log.urls')),
]
