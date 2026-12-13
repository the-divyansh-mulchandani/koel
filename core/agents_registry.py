import os


BASE_DIR = Path(__file__).resolve().parent.parent


def get_agents_registry():
    """Get the agents registry from environment variables."""
    try:
        import json
        
        env_file = BASE_DIR / '.env'
        
        if not env_file.exists():
            return {}
        
        with open(env_file, 'r') as f:
            content = f.read()
            
        # Parse OLLAMA settings from .env file
        agents = {
            'ollama': {
                'base_url': os.getenv('OLLAMA_BASE_URL', 'http://localhost:11434'),
                'model': os.getenv('OLLAMA_MODEL', 'qwen2.5:32b'),
            },
        }
        
        return agents
        
    except Exception as e:
        print(f"Error loading agents registry: {e}")
        return {}
