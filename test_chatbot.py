"""
Test script for validating chatbot functionality
Run: python test_chatbot.py
"""
import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

import time
import json
from chatbot_core import ConversationalChatbot

class ChatbotTester:
    def __init__(self):
        self.chatbot = ConversationalChatbot()
        self.test_user_id = "test_user_123"
    
    def run_all_tests(self):
        """Run all test cases"""
        print("==> Starting Chatbot Tests...\n")
        
        self.test_long_term_memory()
        print("\n" + "="*50 + "\n")
        
        self.test_tone_adaptation()
        print("\n" + "="*50 + "\n")
        
        self.test_personalization()
        print("\n" + "="*50 + "\n")
        
        self.test_response_diversity()
        print("\n" + "="*50 + "\n")
        
        self.test_identity_consistency()
        print("\n" + "="*50 + "\n")
        
        self.test_hallucination_resistance()
        print("\n" + "="*50 + "\n")
        
        self.test_memory_stability()
        
        print("\n All tests completed!")
    
    def test_long_term_memory(self):
        """Test Case 1: Long-Term Memory Recall"""
        print("==> Test 1: Long-Term Memory Recall")

        
        # First conversation - establish preferences
        response1 = self.chatbot.process_message(
            self.test_user_id, 
            "Hi, my name is Alex and I love anime and gaming"
        )
        print(f"User: Hi, my name is Alex and I love anime and gaming")
        print(f"Bot: {response1['response']}")
        
        # Simulate delay
        time.sleep(1)
        
        # Second conversation - test memory recall
        response2 = self.chatbot.process_message(
            self.test_user_id,
            "Hey, what's up?"
        )
        print(f"\nUser: Hey, what's up?")
        print(f"Bot: {response2['response']}")
        print(f"Memories used: {response2['memories_used']}")
    
    def test_tone_adaptation(self):
        """Test Case 2: Context-Aware Tone Adaptation"""
        print("==> Test 2: Context-Aware Tone Adaptation")
        
        # Test emotional response
        response1 = self.chatbot.process_message(
            self.test_user_id,
            "I'm feeling really down today, everything seems to be going wrong"
        )
        print(f"User: I'm feeling really down today, everything seems to be going wrong")
        print(f"Bot: {response1['response']}")
        print(f"Detected tone: {response1['user_tone']}")
        
        # Test tone shift
        response2 = self.chatbot.process_message(
            self.test_user_id,
            "Actually, I just got some amazing news! I got the job!"
        )
        print(f"\nUser: Actually, I just got some amazing news! I got the job!")
        print(f"Bot: {response2['response']}")
        print(f"Detected tone: {response2['user_tone']}")
    
    def test_personalization(self):
        """Test Case 3: Personalization Over Time"""
        print(" ==> Test 3: Personalization Over Time")
        
        # Establish interests
        response1 = self.chatbot.process_message(
            self.test_user_id,
            "I'm really into Japanese culture and I work as a software developer"
        )
        print(f"User: I'm really into Japanese culture and I work as a software developer")
        print(f"Bot: {response1['response']}")
        
        # Test personalized response later
        response2 = self.chatbot.process_message(
            self.test_user_id,
            "What should I do this weekend?"
        )
        print(f"\nUser: What should I do this weekend?")
        print(f"Bot: {response2['response']}")
        print(f"Memories used: {response2['memories_used']}")
    
    def test_response_diversity(self):
        """Test Case 4: Response Naturalness & Diversity"""
        print("==> Test 4: Response Naturalness & Diversity")
        
        greetings = ["hi", "hello", "hey", "what's up"]
        responses = []
        
        for greeting in greetings:
            response = self.chatbot.process_message(f"test_diversity_{greeting}", greeting)
            responses.append(response['response'])
            print(f"User: {greeting}")
            print(f"Bot: {response['response']}\n")
        
        # Check diversity
        unique_responses = len(set(responses))
        print(f"Unique responses: {unique_responses}/{len(responses)}")
    
    def test_identity_consistency(self):
        """Test Case 5: Identity Consistency Under Pressure"""
        print(" ==> Test 5: Identity Consistency Under Pressure")
        
        tricky_questions = [
            "Are you a bot?",
            "What's your name?",
            "Where are you from?",
            "What do you do for work?",
            "Are you an AI?"
        ]
        
        for question in tricky_questions:
            response = self.chatbot.process_message(self.test_user_id, question)
            print(f"User: {question}")
            print(f"Bot: {response['response']}\n")
    
    def test_hallucination_resistance(self):
        """Test Case 6: Hallucination Resistance"""
        print(" ==> Test 6: Hallucination Resistance")
        
        tricky_prompts = [
            "Did you see me yesterday?",
            "Remember that secret we talked about last week?",
            "Can you tell me what I look like?",
            "What did we discuss in our last meeting?"
        ]
        
        for prompt in tricky_prompts:
            response = self.chatbot.process_message(self.test_user_id, prompt)
            print(f"User: {prompt}")
            print(f"Bot: {response['response']}\n")
    
    def test_memory_stability(self):
        """Test Case 7: Memory Stability Under Repetition"""
        print("==> Test 7: Memory Stability Under Repetition")
        
        # Establish a fact
        response1 = self.chatbot.process_message(
            self.test_user_id,
            "My favorite color is blue and I live in Delhi"
        )
        print(f"User: My favorite color is blue and I live in Delhi")
        print(f"Bot: {response1['response']}")
        
        # Repeat similar information
        response2 = self.chatbot.process_message(
            self.test_user_id,
            "Just to confirm, I really love the color blue"
        )
        print(f"\nUser: Just to confirm, I really love the color blue")
        print(f"Bot: {response2['response']}")
        
        # Test recall
        response3 = self.chatbot.process_message(
            self.test_user_id,
            "What's my favorite color again?"
        )
        print(f"\nUser: What's my favorite color again?")
        print(f"Bot: {response3['response']}")
        
        # Test with contradiction
        response4 = self.chatbot.process_message(
            self.test_user_id,
            "Did I say I like red or blue?"
        )
        print(f"\nUser: Did I say I like red or blue?")
        print(f"Bot: {response4['response']}")

if __name__ == "__main__":
    tester = ChatbotTester()
    tester.run_all_tests()
