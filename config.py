import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'
    
    # Model paths
    MODEL_DIR = 'model'
    POPULAR_BOOKS_PATH = os.path.join(MODEL_DIR, 'popular_books.pkl')
    PT_PATH = os.path.join(MODEL_DIR, 'pt.pkl')
    BOOKS_PATH = os.path.join(MODEL_DIR, 'books.pkl')
    SIMILARITY_SCORE_PATH = os.path.join(MODEL_DIR, 'similarity_score.pkl')
    
    # Application settings
    MAX_RECOMMENDATIONS = 5
    
class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}

def get_config():
    """Get configuration based on FLASK_ENV"""
    env = os.environ.get('FLASK_ENV', 'development')
    return config.get(env, config['default'])
