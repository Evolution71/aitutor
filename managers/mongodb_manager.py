"""
MongoDB Connection Manager for AI Tutor System
Centralized MongoDB connection and collection access
"""

from pymongo import MongoClient
from typing import Optional
import os
import logging
from dotenv import load_dotenv

from shared.logging_config import get_logger

logger = get_logger(__name__)


# Load environment variables from .env file
load_dotenv()

logger = logging.getLogger(__name__)

class MongoDBManager:
    """Singleton MongoDB connection manager"""
    
    _instance = None
    _client = None
    _db = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(MongoDBManager, cls).__new__(cls)
        return cls._instance
    
    def __init__(self):
        # Defer connection until a URI is available or connect() is called.
        # This prevents import-time failures in environments where
        # MONGODB_URI is not set (for example during local dev or tests).
        if self._client is None:
            mongo_uri = os.getenv('MONGODB_URI')
            if mongo_uri:
                try:
                    self._connect()
                except Exception as e:
                    # Log the failure but don't raise during import.
                    logger.error(f"[MONGODB] Initial connection failed (deferred): {e}")
                    self._client = None
                    self._db = None
            else:
                logger.warning(
                    "[MONGODB] MONGODB_URI not found in environment; "
                    "connection will be deferred until `connect()` is called."
                )
    
    def _connect(self):
        """Establish MongoDB connection"""
        try:
            # Get connection string from environment variable
            mongo_uri = os.getenv('MONGODB_URI')
            if not mongo_uri:
                raise ValueError(
                    "MONGODB_URI not found in environment variables. "
                    "Please create a .env file with MONGODB_URI. "
                    "See .env.example for template."
                )

            db_name = os.getenv('MONGODB_DB_NAME', 'ai_tutor')

            self._client = MongoClient(mongo_uri)
            self._db = self._client[db_name]

            # Test connection
            self._client.admin.command('ping')
            logger.info(f"[MONGODB] Connected to database: {db_name}")
            
        except Exception as e:
            logger.error(f"[MONGODB] Connection failed: {e}")
            raise
    
    @property
    def db(self):
        """Get database instance"""
        if self._db is None:
            raise RuntimeError(
                "MongoDB is not connected. Set MONGODB_URI or call `mongo_db.connect()` to establish a connection."
            )
        return self._db
    
    @property
    def users(self):
        """Get users collection"""
        return self.db['users']
    
    @property
    def perseus_questions(self):
        """Get perseus_questions collection"""
        return self.db['perseus_questions']
    
    @property
    def dash_questions(self):
        """Get dash_questions collection"""
        return self.db['dash_questions']
    
    @property
    def skills(self):
        """Get skills collection"""
        return self.db['skills']
    
    @property
    def generated_skills(self):
        """Get generated_skills collection"""
        return self.db['generated_skills']
    
    @property
    def scraped_questions(self):
        """Get scraped_questions collection"""
        return self.db['scraped_questions']

    @property
    def subject_assessments(self):
        """Get subject_assessments collection"""
        return self.db['subject_assessments']

    @property
    def sessions(self):
        """Get sessions collection for active tutoring session state"""
        return self.db['sessions']
    
    def test_connection(self):
        """Test if MongoDB connection is working"""
        try:
            if not self._client or not self._db:
                logger.warning("[MONGODB] test_connection called but no client is connected")
                return False
            self._client.admin.command('ping')
            collections = self._db.list_collection_names()
            logger.info(f"[MONGODB] Connection OK. Collections: {collections}")
            return True
        except Exception as e:
            logger.error(f"[MONGODB] Connection test failed: {e}")
            return False
    
    def close(self):
        """Close MongoDB connection"""
        if self._client:
            self._client.close()
            logger.info("[MONGODB] Connection closed")

    def connect(self):
        """Public method to establish connection on demand.

        Raises exceptions from the underlying connection attempt so callers
        can handle failures explicitly.
        """
        return self._connect()

    @property
    def is_connected(self):
        """Whether the manager currently has an active DB connection."""
        return self._client is not None and self._db is not None

# Create global instance
mongo_db = MongoDBManager()

