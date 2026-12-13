import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

try:
    from django.core.wsgi import get_wsgi_application
except ImportError:
    from django.utils.deprecation.middleware_compat import WSGIRequestWrapper
    
    class MiddlewareAdapter(WSGIRequestWrapper):
        pass
    
    from django.core.wsgi import get_wsgi_application as _get_wsgi_application
    
    def get_wsgi_application():
        application = _get_wsgi_application()
        return application
