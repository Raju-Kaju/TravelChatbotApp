"""
Configuration settings for the Travel Chatbot application
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class Config:
    """Base configuration"""
    
    # OpenAI Configuration
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY')
    OPENAI_MODEL = os.environ.get('OPENAI_MODEL', 'gpt-4')
    OPENAI_TEMPERATURE = float(os.environ.get('OPENAI_TEMPERATURE', '0.7'))
    OPENAI_MAX_TOKENS = int(os.environ.get('OPENAI_MAX_TOKENS', '1000'))
    
    # Vector Database Configuration
    CHROMA_DB_PATH = os.environ.get('CHROMA_DB_PATH', './data/chroma_db')
    EMBEDDING_MODEL = os.environ.get('EMBEDDING_MODEL', 'text-embedding-ada-002')
    CHUNK_SIZE = int(os.environ.get('CHUNK_SIZE', '1024'))
    CHUNK_OVERLAP = int(os.environ.get('CHUNK_OVERLAP', '200'))
    MAX_FILE_SIZE_MB = int(os.environ.get('MAX_FILE_SIZE_MB', '50'))
    
    # Search Configuration
    SEARCH_TYPE = os.environ.get('SEARCH_TYPE', 'hybrid')  # semantic, keyword, hybrid
    TOP_K_RESULTS = int(os.environ.get('TOP_K_RESULTS', '5'))
    SEMANTIC_WEIGHT = float(os.environ.get('SEMANTIC_WEIGHT', '0.7'))
    KEYWORD_WEIGHT = float(os.environ.get('KEYWORD_WEIGHT', '0.3'))
    
    # Chat Configuration
    CONVERSATION_MEMORY_SIZE = int(os.environ.get('CONVERSATION_MEMORY_SIZE', '10'))
    MAX_CONTEXT_MESSAGES = int(os.environ.get('MAX_CONTEXT_MESSAGES', '10'))
    
    # Session Configuration
    SESSION_TYPE = 'filesystem'
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    @staticmethod
    def init_app(app):
        """Initialize application"""
        pass


class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False


class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False


class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True


# Configuration dictionary
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
