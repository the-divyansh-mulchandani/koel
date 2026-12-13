import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


class SecurityMiddleware:
    """Security middleware for HTTPS, CORS, Helmet headers."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Set secure cookies if not in debug mode
        if not os.getenv('DEBUG', 'true').lower() == 'true':
            response.set_cookie(
                key='sessionid',
                value=request.session.session_key,
                max_age=86400 * 7,
                httponly=True,
                samesite='Lax',
                secure=True,
            )

        # Add security headers (Helmet-equivalent)
        response['X-Content-Type-Options'] = 'nosniff'
        response['X-XSS-Protection'] = '1; mode=block'
        response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        response['X-Frame-Options'] = 'DENY'
        response['Content-Security-Policy'] = (
            "default-src 'self'; script-src 'self' 'unsafe-inline' https://;"
            "style-src 'self' 'unsafe-inline'"
        )

        return response


class RotatingFileHandler(logging.handlers.RotatingFileHandler):
    """Custom rotating file handler for Django logs."""

    def __init__(self, filename, maxBytes=10485760, backupCount=10, encoding='utf-8'):
        super().__init__(filename, maxBytes=maxBytes, backupCount=backupCount, encoding=encoding)


class KafkaHandler(logging.handlers.RotatingFileHandler):
    """Custom handler that sends logs to Kafka."""

    def __init__(self, topic=None, bootstrap_servers=None):
        from kafka import KafkaProducer
        
        self.topic = topic or 'koel-events'
        self.bootstrap_servers = bootstrap_servers or 'localhost:9092'
        
        try:
            self.producer = KafkaProducer(bootstrap_servers=self.bootstrap_servers)
        except Exception as e:
            print(f"Kafka connection failed: {e}")

    def emit(self, record):
        """Send log record to Kafka."""
        try:
            message = {
                'timestamp': record.created.isoformat(),
                'level': record.levelname,
                'logger': record.name,
                'message': record.getMessage(),
            }
            
            self.producer.send(
                topic=self.topic,
                value=message.encode('utf-8'),
            )
        except Exception as exc:
            self.handleError(record)
