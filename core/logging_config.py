import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


def get_log_directory():
    """Get the logs directory path."""
    return BASE_DIR / 'logs'


def configure_logging():
    """Configure Django logging with RotatingFileHandler and Kafka handler."""
    from django.conf import settings
    
    log_dir = get_log_directory()
    
    if not os.path.exists(log_dir):
        os.makedirs(log_dir)
    
    # Configure file handler (RotatingFileHandler)
    file_handler = {
        'class': 'logging.handlers.RotatingFileHandler',
        'filename': str(log_dir / 'django.log'),
        'maxBytes': 10485760,  # 10MB
        'backupCount': 10,
        'encoding': 'utf-8',
    }
    
    # Configure Kafka handler
    kafka_handler = {
        'class': 'koel.agents.kafka.KafkaHandler',
        'topic': os.getenv('KAFKA_TOPIC_NAME', 'koel-events'),
        'bootstrap_servers': os.getenv('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092'),
    }
    
    logging_config = {
        'version': 1,
        'disable_existing_loggers': False,
        'formatters': {
            'verbose': {
                'format': '{levelname} {asctime} {module} {process:d} {thread:d} {message}',
                'style': '{',
            },
        },
        'handlers': {
            'file': file_handler,
            'kafka': kafka_handler,
        },
        'root': {
            'handlers': ['file', 'kafka'],
            'level': 'INFO',
        },
    }
    
    return logging_config
