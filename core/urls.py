from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

urlpatterns = [
    path('api/docs/', SpectacularSwaggerView.as_view(url_pattern='api/schema/'), name='swagger-ui'),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
]

if __name__ == '__main__':
    import os
    from django.core.management import execute_from_command_line
    
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
    
    from django.conf import settings
    if not settings.DEBUG:
        media_root = BASE_DIR / 'media'
        static_url = '/static/'
        media_url = '/media/'
        
        # Configure media and static files for production
        settings.MEDIA_ROOT = media_root
        settings.MEDIA_URL = media_url
        settings.STATIC_URL = static_url
        
    execute_from_command_line(['manage.py', 'runserver'])
