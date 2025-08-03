from pymongo import MongoClient
import redis
from datetime import datetime, timedelta
import json
import uuid
from config import Config

class DatabaseManager:
    def __init__(self):
        # MongoDB setup
        self.mongo_client = MongoClient(Config.MONGODB_URI)
        self.db = self.mongo_client.chatbot_db
        self.users_collection = self.db.users
        self.conversations_collection = self.db.conversations
        self.memories_collection = self.db.memories
        
        # Redis setup for session management
        self.redis_client = redis.from_url(Config.REDIS_URL, decode_responses=True)
        
        # Create indexes
        self.users_collection.create_index("user_id", unique=True)
        self.conversations_collection.create_index("user_id")
        self.memories_collection.create_index("user_id")
    
    def get_or_create_user(self, user_id):
        """Get or create user profile"""
        user = self.users_collection.find_one({"user_id": user_id})
        if not user:
            user = {
                "user_id": user_id,
                "created_at": datetime.utcnow(),
                "preferences": {},
                "conversation_count": 0,
                "personality_profile": {}
            }
            self.users_collection.insert_one(user)
        return user
    
    def update_user_preferences(self, user_id, preferences):
        """Update user preferences"""
        self.users_collection.update_one(
            {"user_id": user_id},
            {"$set": {"preferences": preferences, "updated_at": datetime.utcnow()}}
        )
    
    def save_conversation(self, user_id, conversation_data):
        """Save conversation to database"""
        conversation = {
            "user_id": user_id,
            "conversation_id": str(uuid.uuid4()),
            "messages": conversation_data,
            "created_at": datetime.utcnow()
        }
        self.conversations_collection.insert_one(conversation)
        
        # Update conversation count
        self.users_collection.update_one(
            {"user_id": user_id},
            {"$inc": {"conversation_count": 1}}
        )
    
    def get_user_conversation_history(self, user_id, limit=5):
        """Get recent conversation history"""
        conversations = self.conversations_collection.find(
            {"user_id": user_id}
        ).sort("created_at", -1).limit(limit)
        return list(conversations)
    
    def save_memory(self, user_id, memory_type, content, importance=1):
        """Save a memory about the user"""
        memory = {
            "user_id": user_id,
            "memory_id": str(uuid.uuid4()),
            "type": memory_type,  # 'preference', 'fact', 'emotion', 'event'
            "content": content,
            "importance": importance,
            "created_at": datetime.utcnow(),
            "accessed_count": 0
        }
        self.memories_collection.insert_one(memory)
    
    def get_user_memories(self, user_id, memory_type=None, limit=10):
        """Retrieve user memories"""
        query = {"user_id": user_id}
        if memory_type:
            query["type"] = memory_type
        
        memories = self.memories_collection.find(query).sort("importance", -1).limit(limit)
        return list(memories)
    
    def update_memory_access(self, memory_id):
        """Update memory access count"""
        self.memories_collection.update_one(
            {"memory_id": memory_id},
            {"$inc": {"accessed_count": 1}}
        )
    
    def set_session_context(self, user_id, context, expiry=3600):
        """Set session context in Redis"""
        self.redis_client.setex(f"session:{user_id}", expiry, json.dumps(context))
    
    def get_session_context(self, user_id):
        """Get session context from Redis"""
        context = self.redis_client.get(f"session:{user_id}")
        return json.loads(context) if context else {}