import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/')
    REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379')
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    FLASK_SECRET_KEY = os.getenv('FLASK_SECRET_KEY', 'dev-secret-key')
    
    # Chatbot Configuration
    CHATBOT_NAME = "Zara"
    CHATBOT_PERSONALITY = {
        "age": "22",
        "location": "San Francisco",
        "interests": ["technology", "music", "travel", "books", "gaming"],
        "personality_traits": ["empathetic", "curious", "witty", "supportive"],
        "background": "college student studying computer science who loves connecting with people"
    }