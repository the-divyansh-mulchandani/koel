#!/usr/bin/env python
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

try:
    from django.core.management import execute_from_command_line
except ImportError as exc:
    raise ImportError(
        "Couldn't import Django. Are you sure it's installed and "
        "available on PYTHONPATH?"
    ) from exc


def main():
    """Main entry point for Django management commands."""
    
    # Check if running in production mode
    debug = os.getenv('DEBUG', 'true').lower() == 'true'
    
    # Configure media and static files for production
    if not debug:
        media_root = BASE_DIR / 'media'
        static_url = '/static/'
        media_url = '/media/'
        
        from django.conf import settings
        
        try:
            settings.MEDIA_ROOT = media_root
            settings.MEDIA_URL = media_url
            settings.STATIC_URL = static_url
            
            # Configure SSL/TLS for production
            ssl_options = {
                'certfile': str(media_root / 'server.crt'),
                'keyfile': str(media_root / 'server.key'),
            }
            
        except Exception as e:
            print(f"Production configuration error: {e}")
    
    execute_from_command_line(['manage.py', main.__name__])


if __name__ == '__main__':
    main()
