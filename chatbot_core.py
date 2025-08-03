from database import DatabaseManager
from memory_manager import MemoryManager
from personality import PersonalityEngine
from llm_interface import LLMInterface
from datetime import datetime
import uuid

class ConversationalChatbot:
    def __init__(self):
        self.db = DatabaseManager()
        self.memory_manager = MemoryManager(self.db)
        self.personality = PersonalityEngine()
        self.llm = LLMInterface()
    
    def process_message(self, user_id, message, session_id=None):
        """Main method to process user message and generate response"""
        # Get or create user profile
        user = self.db.get_or_create_user(user_id)
        
        # Extract and save new memories from user message
        self.memory_manager.extract_and_save_memories(user_id, message)
        
        # Get session context
        session_context = self.db.get_session_context(user_id)
        if not session_context:
            session_context = {"messages": [], "session_start": datetime.utcnow().isoformat()}
        
        # Add user message to session
        session_context["messages"].append({
            "role": "user",
            "content": message,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        # Determine if this is a greeting
        is_greeting = self._is_greeting_message(message)
        
        # Get relevant memories
        relevant_memories = self.memory_manager.get_relevant_memories(user_id, message)
        
        # Determine conversation tone
        user_tone = self.personality.adapt_tone(message, user)
        
        # Build context for LLM
        llm_context = {
            "memories": relevant_memories,
            "conversation_history": session_context["messages"],
            "user_tone": user_tone,
            "is_greeting": is_greeting,
            "returning_user": user["conversation_count"] > 0
        }
        
        # Generate response
        if is_greeting and user["conversation_count"] == 0:
            # First time user
            response = self.personality.generate_greeting()
            response += " I'm Zara! What brings you here today?"
        elif is_greeting:
            # Returning user
            response = self.personality.generate_greeting({"returning_user": True})
            if relevant_memories:
                memory_callback = self._create_memory_callback(relevant_memories)
                if memory_callback:
                    response += f" {memory_callback}"
        else:
            response = self.llm.generate_response(message, llm_context)
            response = self.personality.add_personality_flair(response, user_tone)
        
        # Add response to session
        session_context["messages"].append({
            "role": "assistant",
            "content": response,
            "timestamp": datetime.utcnow().isoformat()
        })
        
        # Update session context
        self.db.set_session_context(user_id, session_context)
        
        # Save conversation if session is getting long
        if len(session_context["messages"]) >= 20:
            self.db.save_conversation(user_id, session_context["messages"])
            # Reset session but keep some context
            session_context["messages"] = session_context["messages"][-4:]
            self.db.set_session_context(user_id, session_context)
        
        return {
            "response": response,
            "user_tone": user_tone,
            "memories_used": len(relevant_memories),
            "session_length": len(session_context["messages"])
        }
    
    def _is_greeting_message(self, message):
        """Check if message is a greeting"""
        greetings = ["hi", "hello", "hey", "yo", "sup", "what's up", "howdy", "greetings"]
        return message.lower().strip() in greetings or any(greeting in message.lower() for greeting in greetings)
    
    def _create_memory_callback(self, memories):
        """Create a natural callback to previous conversations"""
        if not memories:
            return None
        
        preference_memories = [m for m in memories if m['type'] == 'preference']
        if preference_memories:
            memory = preference_memories[0]
            self.db.update_memory_access(memory['memory_id'])
            return f"How's your {memory['content'].split()[-1]} going?"
        
        return None
    
    def get_user_stats(self, user_id):
        """Get user statistics"""
        user = self.db.get_or_create_user(user_id)
        memories = self.db.get_user_memories(user_id)
        
        return {
            "conversation_count": user["conversation_count"],
            "memories_stored": len(memories),
            "account_created": user["created_at"],
            "memory_breakdown": {
                "preferences": len([m for m in memories if m['type'] == 'preference']),
                "facts": len([m for m in memories if m['type'] == 'fact']),
                "emotions": len([m for m in memories if m['type'] == 'emotion'])
            }
        }