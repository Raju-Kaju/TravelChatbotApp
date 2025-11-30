"""
Web Search Service using DuckDuckGo
Provides free web search capabilities for the chatbot
"""
import logging
from typing import List, Dict, Any
from duckduckgo_search import DDGS

logger = logging.getLogger(__name__)


class WebSearchService:
    """Service for performing web searches using DuckDuckGo"""
    
    def __init__(self):
        """Initialize web search service"""
        self.ddgs = DDGS()
        logger.info("DuckDuckGo search service initialized")
    
    def search(self, query: str, max_results: int = 5) -> List[Dict[str, Any]]:
        """
        Search the web using DuckDuckGo
        
        Args:
            query: Search query string
            max_results: Maximum number of results to return
            
        Returns:
            List of search results
        """
        try:
            logger.info(f"Performing web search for: {query}")
            
            # Perform search
            results = list(self.ddgs.text(
                keywords=query,
                max_results=max_results
            ))
            
            # Format results
            formatted_results = []
            for result in results:
                formatted_results.append({
                    'title': result.get('title', ''),
                    'snippet': result.get('body', ''),
                    'url': result.get('href', ''),
                    'source': 'DuckDuckGo'
                })
            
            logger.info(f"Web search completed: {len(formatted_results)} results found")
            return formatted_results
            
        except Exception as e:
            logger.error(f"Web search failed: {e}")
            # Return empty results instead of raising exception
            return []
    
    def is_available(self) -> bool:
        """Check if web search service is available"""
        try:
            # Test search
            results = list(self.ddgs.text(keywords="test", max_results=1))
            return len(results) > 0
        except Exception as e:
            logger.warning(f"Web search service unavailable: {e}")
            return False
