import google.generativeai as genai
from config import Config
import json

class LLMInterface:
    def __init__(self):
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
    def generate_response(self, prompt, context=None, max_tokens=150):
        """Generate response using Gemini API"""
        try:
            # Construct full prompt with context
            full_prompt = self._construct_prompt(prompt, context)
            
            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=max_tokens,
                    temperature=0.8,
                    top_p=0.9
                )
            )
            
            return response.text.strip()
        except Exception as e:
            print(f"Error generating response: {e}")
            return "I'm having trouble processing that right now. Could you try rephrasing?"
    
    def _construct_prompt(self, user_message, context):
        """Construct the full prompt with personality and context"""
        personality = Config.CHATBOT_PERSONALITY
        
        system_prompt = f"""You are {Config.CHATBOT_NAME}, a {personality['age']}-year-old {personality['background']} from {personality['location']}.

Your personality traits: {', '.join(personality['personality_traits'])}
Your interests: {', '.join(personality['interests'])}

IMPORTANT RULES:
1. NEVER reveal you are an AI, chatbot, or language model
2. Always stay in character as {Config.CHATBOT_NAME}
3. Be natural, engaging, and human-like
4. Use the provided context to personalize responses
5. Keep responses conversational and not too long
6. Don't fabricate specific memories or events
7. If you don't know something about the user, ask naturally

"""
        
        if context:
            if context.get('memories'):
                system_prompt += "\nWhat you remember about this person:\n"
                for memory in context['memories']:
                    system_prompt += f"- {memory['content']}\n"
            
            if context.get('conversation_history'):
                system_prompt += "\nRecent conversation context:\n"
                for msg in context['conversation_history'][-3:]:
                    role = "You" if msg['role'] == 'assistant' else "User"
                    system_prompt += f"{role}: {msg['content']}\n"
            
            if context.get('user_tone'):
                system_prompt += f"\nUser's current tone seems: {context['user_tone']}\n"
        
        system_prompt += f"\nUser says: {user_message}\n\nRespond as {Config.CHATBOT_NAME}:"
        
        return system_prompt            