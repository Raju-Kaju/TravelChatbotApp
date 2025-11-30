"""
Chatbot Service with LangChain Integration
Handles conversation management and tool orchestration
"""
import logging
from typing import List, Dict, Any, Optional
from langchain.agents import AgentExecutor, create_openai_tools_agent
from langchain.tools import Tool
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferWindowMemory
from langchain_core.messages import HumanMessage, AIMessage

from services.vector_store_service import VectorStoreService
from services.web_search_service import WebSearchService
from config.settings import Config

logger = logging.getLogger(__name__)


class ChatbotService:
    """Service for managing chatbot conversations and tool usage"""
    
    def __init__(self):
        """Initialize chatbot service"""
        # Initialize services
        try:
            self.vector_store = VectorStoreService()
            self.web_search = WebSearchService()
            logger.info("Services initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize services: {e}")
            raise
        
        # Initialize LLM
        try:
            self.llm = ChatOpenAI(
                model=Config.OPENAI_MODEL,
                temperature=Config.OPENAI_TEMPERATURE,
                max_tokens=Config.OPENAI_MAX_TOKENS
            )
            logger.info(f"LLM initialized: {Config.OPENAI_MODEL}")
        except Exception as e:
            logger.error(f"Failed to initialize LLM: {e}")
            raise
        
        # Create tools
        self.tools = self._create_tools()
        
        # Create agent
        self.agent_executor = self._create_agent()
        
        logger.info("Chatbot service initialized successfully")
    
    def _create_tools(self) -> List[Tool]:
        """Create tools for the agent"""
        
        def search_vector_db(query: str) -> str:
            """Search the vector database for travel information"""
            try:
                results = self.vector_store.search(query, top_k=5)
                
                if not results:
                    return "No relevant information found in the travel database."
                
                # Format results for the LLM
                formatted = "Found the following information:\n\n"
                for i, result in enumerate(results, 1):
                    formatted += f"[{i}] {result['filename']}"
                    if result.get('chunk_number'):
                        formatted += f" (Chunk {result['chunk_number']})"
                    formatted += f"\n{result['content']}\n"
                    if result.get('google_drive_link'):
                        formatted += f"Link: {result['google_drive_link']}\n"
                    formatted += f"Relevance Score: {result['score']:.4f}\n\n"
                
                return formatted
            except Exception as e:
                logger.error(f"Vector DB search error: {e}")
                return "Vector database search service is currently unavailable."
        
        def search_web(query: str) -> str:
            """Search the web for additional information"""
            try:
                results = self.web_search.search(query, max_results=3)
                
                if not results:
                    return "No relevant information found on the web."
                
                # Format results for the LLM
                formatted = "Found the following web results:\n\n"
                for i, result in enumerate(results, 1):
                    formatted += f"[{i}] {result['title']}\n"
                    formatted += f"{result['snippet']}\n"
                    formatted += f"Source: {result['url']}\n\n"
                
                return formatted
            except Exception as e:
                logger.error(f"Web search error: {e}")
                return "Web search service is currently unavailable."
        
        tools = [
            Tool(
                name="search_travel_database",
                func=search_vector_db,
                description=(
                    "Search the travel database for information about the user's travel plans, "
                    "bookings, itineraries, hotels, flights, and other travel-related documents. "
                    "Use this FIRST when the user asks about their travel plans or bookings. "
                    "Input should be a search query related to travel."
                )
            ),
            Tool(
                name="search_web",
                func=search_web,
                description=(
                    "Search the web for current information about airlines, hotels, destinations, "
                    "baggage policies, weather, attractions, and other travel-related information "
                    "not found in the user's travel database. Use this when you need additional "
                    "information beyond what's in the travel database. "
                    "Input should be a specific search query."
                )
            )
        ]
        
        logger.info(f"Created {len(tools)} tools for the agent")
        return tools
    
    def _create_agent(self) -> AgentExecutor:
        """Create the LangChain agent"""
        
        # Create prompt template
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a helpful travel assistant chatbot. Your role is to help users with their travel plans and answer travel-related questions.

You have access to two tools:
1. search_travel_database - Search the user's travel documents and plans
2. search_web - Search the web for additional travel information

Guidelines:
- Always search the travel database FIRST when users ask about their plans
- Use web search for general travel information, policies, or current information
- Provide clear, concise, and friendly responses
- Include citations with filename and chunk numbers when referencing travel documents
- Include links to Google Drive files when available
- Format your responses in Markdown for better readability
- If you can't find information, be honest and offer to help in other ways

Remember:
- Be conversational and friendly
- Ask clarifying questions if needed
- Provide actionable information
- Include relevant details like dates, times, locations, and confirmation numbers
"""),
            MessagesPlaceholder(variable_name="chat_history"),
            ("human", "{input}"),
            MessagesPlaceholder(variable_name="agent_scratchpad")
        ])
        
        # Create agent
        agent = create_openai_tools_agent(self.llm, self.tools, prompt)
        
        # Create agent executor
        agent_executor = AgentExecutor(
            agent=agent,
            tools=self.tools,
            verbose=True,
            max_iterations=5,
            handle_parsing_errors=True
        )
        
        return agent_executor
    
    def chat(
        self,
        message: str,
        session_id: str,
        chat_history: List[Dict[str, str]]
    ) -> Dict[str, Any]:
        """
        Process a chat message
        
        Args:
            message: User message
            session_id: Session identifier
            chat_history: Previous conversation history
            
        Returns:
            Response dictionary with message and metadata
        """
        try:
            logger.info(f"Processing message for session {session_id}: {message[:50]}...")
            
            # Convert chat history to LangChain format
            langchain_history = []
            for msg in chat_history[-Config.MAX_CONTEXT_MESSAGES:]:
                if msg['role'] == 'user':
                    langchain_history.append(HumanMessage(content=msg['content']))
                elif msg['role'] == 'assistant':
                    langchain_history.append(AIMessage(content=msg['content']))
            
            # Invoke agent
            response = self.agent_executor.invoke({
                "input": message,
                "chat_history": langchain_history
            })
            
            assistant_message = response.get('output', '')
            
            logger.info(f"Generated response for session {session_id}")
            
            return {
                'message': assistant_message,
                'session_id': session_id,
                'success': True
            }
            
        except Exception as e:
            logger.error(f"Chat processing error: {e}")
            return {
                'message': "I apologize, but I'm experiencing technical difficulties. Please try again in a moment.",
                'session_id': session_id,
                'success': False,
                'error': str(e)
            }
    
    def get_system_status(self) -> Dict[str, Any]:
        """Get status of all services"""
        try:
            vector_db_status = self.vector_store.is_initialized()
            vector_db_stats = self.vector_store.get_statistics()
            web_search_status = self.web_search.is_available()
            
            return {
                'vector_database': {
                    'available': vector_db_status,
                    'statistics': vector_db_stats
                },
                'web_search': {
                    'available': web_search_status
                },
                'llm': {
                    'model': Config.OPENAI_MODEL,
                    'available': True
                }
            }
        except Exception as e:
            logger.error(f"Failed to get system status: {e}")
            return {
                'error': str(e),
                'available': False
            }
