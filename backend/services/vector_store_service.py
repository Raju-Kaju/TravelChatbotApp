"""
Vector Store Service for Chroma DB integration
Handles semantic search over indexed documents
"""
import os
import logging
from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

from config.settings import Config

logger = logging.getLogger(__name__)


class VectorStoreService:
    """Service for interacting with Chroma vector database"""
    
    def __init__(self):
        """Initialize vector store service"""
        self.db_path = Config.CHROMA_DB_PATH
        self.embedding_model = Config.EMBEDDING_MODEL
        self.top_k = Config.TOP_K_RESULTS
        
        # Initialize OpenAI embeddings
        try:
            # Initialize with minimal parameters for better compatibility
            self.embeddings = OpenAIEmbeddings(
                model=self.embedding_model
            )
            logger.info(f"OpenAI embeddings initialized with model: {self.embedding_model}")
        except Exception as e:
            logger.error(f"Failed to initialize OpenAI embeddings: {e}")
            raise
        
        # Initialize Chroma client
        try:
            self.client = chromadb.PersistentClient(
                path=self.db_path,
                settings=Settings(
                    anonymized_telemetry=False,
                    allow_reset=True
                )
            )
            
            # Get or create collection
            self.collection_name = "cloud_storage_docs"
            
            # Initialize LangChain Chroma wrapper
            self.vector_store = Chroma(
                client=self.client,
                collection_name=self.collection_name,
                embedding_function=self.embeddings
            )
            
            logger.info(f"Chroma vector store initialized at: {self.db_path}")
            
        except Exception as e:
            logger.error(f"Failed to initialize Chroma vector store: {e}")
            raise
    
    def search(
        self,
        query: str,
        top_k: Optional[int] = None,
        filters: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        """
        Search the vector database
        
        Args:
            query: Search query string
            top_k: Number of results to return
            filters: Optional metadata filters
            
        Returns:
            List of search results with metadata
        """
        try:
            k = top_k if top_k else self.top_k
            
            # Perform similarity search
            if filters:
                results = self.vector_store.similarity_search_with_score(
                    query=query,
                    k=k,
                    filter=filters
                )
            else:
                results = self.vector_store.similarity_search_with_score(
                    query=query,
                    k=k
                )
            
            # Format results
            formatted_results = []
            for doc, score in results:
                result = {
                    'content': doc.page_content,
                    'score': float(score),
                    'metadata': doc.metadata,
                    'filename': doc.metadata.get('filename', 'Unknown'),
                    'chunk_number': doc.metadata.get('chunk_number', 0),
                    'file_id': doc.metadata.get('file_id', ''),
                    'provider_id': doc.metadata.get('provider_id', ''),
                    'mime_type': doc.metadata.get('mime_type', ''),
                }
                
                # Add Google Drive link if available
                if doc.metadata.get('file_id') and doc.metadata.get('provider_id') == 'google_drive':
                    result['google_drive_link'] = f"https://drive.google.com/file/d/{doc.metadata.get('file_id')}/view"
                
                formatted_results.append(result)
            
            logger.info(f"Vector search completed: {len(formatted_results)} results found")
            return formatted_results
            
        except Exception as e:
            logger.error(f"Vector search failed: {e}")
            raise
    
    def is_initialized(self) -> bool:
        """Check if vector store is initialized and has documents"""
        try:
            collection = self.client.get_collection(self.collection_name)
            count = collection.count()
            logger.info(f"Vector store has {count} documents")
            return count > 0
        except Exception as e:
            logger.warning(f"Vector store check failed: {e}")
            return False
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get vector store statistics"""
        try:
            collection = self.client.get_collection(self.collection_name)
            count = collection.count()
            
            return {
                'total_documents': count,
                'collection_name': self.collection_name,
                'embedding_model': self.embedding_model,
                'db_path': self.db_path
            }
        except Exception as e:
            logger.error(f"Failed to get statistics: {e}")
            return {
                'total_documents': 0,
                'error': str(e)
            }
