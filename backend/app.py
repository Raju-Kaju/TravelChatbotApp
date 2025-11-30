"""
Travel Chatbot Flask Application
A conversational AI chatbot with vector database and web search capabilities
"""
import os
import logging
from dotenv import load_dotenv
from flask import Flask, session
from flask_cors import CORS
from flask_session import Session
from datetime import timedelta

# Load environment variables from .env file
load_dotenv()

from routes.chat_routes import create_chat_blueprint
from config.settings import DevelopmentConfig

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def create_app(config_class=DevelopmentConfig):
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Configure session
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
    app.config['SESSION_TYPE'] = 'filesystem'
    app.config['SESSION_FILE_DIR'] = '/tmp/flask_session'
    app.config['SESSION_PERMANENT'] = True
    app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=24)
    
    # Initialize session
    Session(app)
    
    # Enable CORS
    CORS(app, 
         origins=['http://localhost:4200', 'http://127.0.0.1:4200'],  # Angular default port
         supports_credentials=True,
         allow_headers=['Content-Type'],
         methods=['GET', 'POST', 'DELETE', 'OPTIONS'])
    
    # Register blueprints
    chat_bp = create_chat_blueprint()
    app.register_blueprint(chat_bp)
    
    # Health check endpoint
    @app.route('/health')
    def health_check():
        return {
            'status': 'healthy',
            'service': 'Travel Chatbot API'
        }
    
    # Root endpoint
    @app.route('/')
    def index():
        return {
            'service': 'Travel Chatbot API',
            'version': '1.0.0',
            'endpoints': {
                'health': '/health',
                'chat': '/api/chat/message',
                'history': '/api/chat/history',
                'clear': '/api/chat/clear'
            }
        }
    
    logger.info("Flask application initialized successfully")
    return app


if __name__ == '__main__':
    app = create_app()
    
    print("=" * 70)
    print("🤖 Travel Chatbot API Server")
    print("=" * 70)
    print(f"Environment: Development")
    print(f"API URL: http://localhost:5001")
    print(f"Health Check: http://localhost:5001/health")
    print(f"Frontend URL: http://localhost:4200")
    print("=" * 70)
    print("\n🚀 Server starting...\n")
    
    app.run(debug=True, port=5001, host='0.0.0.0')
