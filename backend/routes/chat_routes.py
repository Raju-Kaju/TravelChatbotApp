"""
Chat Routes for Flask API
Handles HTTP endpoints for chatbot interactions
"""
import logging
import uuid
from flask import Blueprint, request, jsonify, session
from typing import Dict, Any, List

from services.chatbot_service import ChatbotService

logger = logging.getLogger(__name__)


def create_chat_blueprint():
    """Create and configure chat blueprint"""
    
    bp = Blueprint('chat', __name__, url_prefix='/api/chat')
    
    # Initialize chatbot service (singleton)
    chatbot_service = ChatbotService()
    
    def get_or_create_session_id() -> str:
        """Get existing session ID or create new one"""
        if 'session_id' not in session:
            session['session_id'] = str(uuid.uuid4())
            session['chat_history'] = []
            logger.info(f"Created new session: {session['session_id']}")
        return session['session_id']
    
    def get_chat_history() -> List[Dict[str, str]]:
        """Get chat history from session"""
        if 'chat_history' not in session:
            session['chat_history'] = []
        return session['chat_history']
    
    def add_to_history(role: str, content: str):
        """Add message to chat history"""
        if 'chat_history' not in session:
            session['chat_history'] = []
        
        session['chat_history'].append({
            'role': role,
            'content': content
        })
        
        # Keep only last N messages
        max_messages = 20  # Keep last 20 messages (10 exchanges)
        if len(session['chat_history']) > max_messages:
            session['chat_history'] = session['chat_history'][-max_messages:]
        
        session.modified = True
    
    @bp.route('/message', methods=['POST'])
    def send_message():
        """
        Send a message to the chatbot
        
        Request body:
        {
            "message": "What are my Hawaii travel plans?"
        }
        
        Response:
        {
            "response": "...",
            "session_id": "...",
            "success": true
        }
        """
        try:
            # Get or create session
            session_id = get_or_create_session_id()
            
            # Get message from request
            data = request.get_json()
            if not data or 'message' not in data:
                return jsonify({
                    'error': 'Message is required',
                    'success': False
                }), 400
            
            user_message = data['message'].strip()
            if not user_message:
                return jsonify({
                    'error': 'Message cannot be empty',
                    'success': False
                }), 400
            
            logger.info(f"Received message from session {session_id}: {user_message[:50]}...")
            
            # Get chat history
            chat_history = get_chat_history()
            
            # Add user message to history
            add_to_history('user', user_message)
            
            # Process message with chatbot
            response = chatbot_service.chat(
                message=user_message,
                session_id=session_id,
                chat_history=chat_history
            )
            
            # Add assistant response to history
            if response.get('success'):
                add_to_history('assistant', response['message'])
            
            return jsonify({
                'response': response['message'],
                'session_id': session_id,
                'success': response.get('success', True)
            })
            
        except Exception as e:
            logger.error(f"Error processing message: {e}")
            return jsonify({
                'error': 'An error occurred processing your message',
                'details': str(e),
                'success': False
            }), 500
    
    @bp.route('/history', methods=['GET'])
    def get_history():
        """
        Get chat history for current session
        
        Response:
        {
            "history": [...],
            "session_id": "...",
            "message_count": 10
        }
        """
        try:
            session_id = get_or_create_session_id()
            chat_history = get_chat_history()
            
            return jsonify({
                'history': chat_history,
                'session_id': session_id,
                'message_count': len(chat_history)
            })
            
        except Exception as e:
            logger.error(f"Error retrieving history: {e}")
            return jsonify({
                'error': 'Failed to retrieve chat history',
                'success': False
            }), 500
    
    @bp.route('/clear', methods=['POST'])
    def clear_history():
        """
        Clear chat history for current session
        
        Response:
        {
            "message": "Chat history cleared",
            "success": true
        }
        """
        try:
            session_id = get_or_create_session_id()
            session['chat_history'] = []
            session.modified = True
            
            logger.info(f"Cleared chat history for session {session_id}")
            
            return jsonify({
                'message': 'Chat history cleared',
                'session_id': session_id,
                'success': True
            })
            
        except Exception as e:
            logger.error(f"Error clearing history: {e}")
            return jsonify({
                'error': 'Failed to clear chat history',
                'success': False
            }), 500
    
    @bp.route('/status', methods=['GET'])
    def get_status():
        """
        Get chatbot system status
        
        Response:
        {
            "status": {...},
            "session_id": "..."
        }
        """
        try:
            session_id = get_or_create_session_id()
            status = chatbot_service.get_system_status()
            
            return jsonify({
                'status': status,
                'session_id': session_id
            })
            
        except Exception as e:
            logger.error(f"Error getting status: {e}")
            return jsonify({
                'error': 'Failed to get system status',
                'success': False
            }), 500
    
    return bp
