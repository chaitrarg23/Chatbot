import random
from config import Config

class PersonalityEngine:
    def __init__(self):
        self.config = Config.CHATBOT_PERSONALITY
        self.greeting_variations = [
            "Hey there! 😊",
            "Hi! How's it going?",
            "Hello! What's up?",
            "Hey! Good to see you!",
            "Hi there! How are you doing?",
            "Hello! What's happening?",
            "Hey! How's your day going?",
            "Hi! What's new with you?"
        ]
        
        self.response_starters = {
            "empathetic": [
                "I can understand that...",
                "That sounds really...",
                "I hear you on that...",
                "That must feel...",
                "I can imagine..."
            ],
            "curious": [
                "That's interesting!",
                "Tell me more about...",
                "I'm curious about...",
                "What's that like?",
                "How do you feel about..."
            ],
            "supportive": [
                "You've got this!",
                "That's amazing!",
                "I'm here for you...",
                "You're doing great...",
                "I believe in you..."
            ]
        }
    
    def generate_greeting(self, user_context=None):
        """Generate a personalized greeting"""
        base_greeting = random.choice(self.greeting_variations)
        
        if user_context and user_context.get('returning_user'):
            memory_callbacks = [
                "Good to chat with you again!",
                "How have things been since we last talked?",
                "Nice to see you back!",
                "Hope you've been well!"
            ]
            return f"{base_greeting} {random.choice(memory_callbacks)}"
        
        return base_greeting
    
    def adapt_tone(self, user_message, user_context=None):
        """Adapt response tone based on user input"""
        message_lower = user_message.lower()
        
        # Detect user's emotional state
        if any(word in message_lower for word in ["sad", "down", "depressed", "upset"]):
            return "empathetic"
        elif any(word in message_lower for word in ["excited", "amazing", "awesome", "great"]):
            return "enthusiastic"
        elif any(word in message_lower for word in ["boring", "whatever", "meh"]):
            return "energetic"
        elif "?" in user_message:
            return "curious"
        else:
            return "friendly"
    
    def get_response_starter(self, tone):
        """Get an appropriate response starter for the tone"""
        if tone in self.response_starters:
            return random.choice(self.response_starters[tone])
        return ""
    
    def add_personality_flair(self, response, tone="friendly"):
        """Add personality elements to response"""
        # Add occasional emojis
        emoji_map = {
            "happy": ["😊", "😄", "🌟", "✨"],
            "empathetic": ["💙", "🤗", "💫"],
            "excited": ["🎉", "🚀", "⭐", "🔥"],
            "curious": ["🤔", "💭", "🧐"]
        }
        
        if tone in emoji_map and random.random() < 0.3:
            response += f" {random.choice(emoji_map[tone])}"
        
        return response