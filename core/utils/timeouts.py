import os


def get_timeout(name='DEFAULT'):
    """Get timeout value from environment variables."""
    timeouts = {
        'DEFAULT': 120,
        'DATABASE_DEFAULT': 5.0,
        'OLLAMA_TIMEOUT': 60.0,
        'SMTP_TIMEOUT': 30.0,
        'KAFKA_TIMEOUT': 10.0,
    }
    
    env_timeout = os.getenv(f'TIMEOUT_{name.upper()}', timeouts.get(name))
    return float(env_timeout) if env_timeout else timeouts[name]
