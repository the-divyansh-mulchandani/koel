import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent


def get_redis_connection():
    """Get Redis connection from environment variables."""
    redis_host = os.getenv('REDIS_HOST', 'localhost')
    redis_port = int(os.getenv('REDIS_PORT', '6379'))
    redis_db = int(os.getenv('REDIS_DB', '0'))
    
    import redis
    
    return redis.Redis(
        host=redis_host,
        port=redis_port,
        db=redis_db,
        decode_responses=True,
    )


def get_session_key(user_id):
    """Generate session key for user."""
    from django.contrib.auth.models import AnonymousUser
    
    if hasattr(user, 'is_authenticated'):
        return f"user:{user.id}"
    
    return "anonymous"


def set_shared_session(session, data):
    """Set shared session data in Redis."""
    redis = get_redis_connection()
    key = f"session:{session.session_key}"
    redis.setex(key, 86400 * 7, str(data))


def get_shared_session(session):
    """Get shared session data from Redis."""
    redis = get_redis_connection()
    key = f"session:{session.session_key}"
    return redis.get(key)
