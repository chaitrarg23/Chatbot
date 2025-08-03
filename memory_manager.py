import re
from datetime import datetime
from database import DatabaseManager

class MemoryManager:
    def __init__(self, db_manager: DatabaseManager):
        self.db = db_manager
        self.preference_patterns = [
            r"i (love|like|enjoy|prefer|hate|dislike) (.+)",
            r"my favorite (.+) is (.+)",
            r"i'm (into|interested in) (.+)",
            r"i work as (.+)",
            r"my name is (.+)",
            r"i live in (.+)",
            r"i'm from (.+)"
        ]
    
    def extract_and_save_memories(self, user_id, message):
        """Extract and save memories from user message"""
        message_lower = message.lower()
        
        # Extract preferences and facts
        for pattern in self.preference_patterns:
            matches = re.findall(pattern, message_lower)
            for match in matches:
                if isinstance(match, tuple):
                    if len(match) == 2:
                        feeling, subject = match
                        memory_content = f"User {feeling}s {subject}"
                        self.db.save_memory(user_id, "preference", memory_content, importance=2)
                    elif len(match) == 1:
                        memory_content = f"User mentioned: {match[0]}"
                        self.db.save_memory(user_id, "fact", memory_content, importance=1)
        
        # Extract emotional state
        emotional_keywords = {
            "happy": ["happy", "excited", "joyful", "great", "awesome", "amazing"],
            "sad": ["sad", "down", "depressed", "upset", "disappointed"],
            "angry": ["angry", "mad", "frustrated", "annoyed", "pissed"],
            "anxious": ["anxious", "worried", "nervous", "stressed", "overwhelmed"]
        }
        
        for emotion, keywords in emotional_keywords.items():
            if any(keyword in message_lower for keyword in keywords):
                memory_content = f"User was feeling {emotion}"
                self.db.save_memory(user_id, "emotion", memory_content, importance=1)
                break
    
    def get_relevant_memories(self, user_id, context=""):
        """Get relevant memories for context"""
        all_memories = self.db.get_user_memories(user_id, limit=20)
        
        # Simple relevance scoring based on recency and importance
        relevant_memories = []
        for memory in all_memories:
            score = memory['importance']
            if context:
                # Boost score if memory content relates to current context
                if any(word in memory['content'].lower() for word in context.lower().split()):
                    score += 1
            
            relevant_memories.append({
                "content": memory['content'],
                "type": memory['type'],
                "score": score,
                "memory_id": memory['memory_id']
            })
        
        # Sort by score and return top memories
        relevant_memories.sort(key=lambda x: x['score'], reverse=True)
        return relevant_memories[:5]