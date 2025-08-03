#!/usr/bin/env python3
"""
Test runner for STAN Chatbot
Usage: python run_tests.py
"""

import os
import sys
import subprocess
from datetime import datetime

def run_tests():
    """Run all chatbot tests and generate report"""
    print("🧪 STAN Chatbot Test Suite")
    print("=" * 50)
    print(f"Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    try:
        # Run the test suite
        result = subprocess.run([sys.executable, 'test_chatbot.py'], 
                              capture_output=True, text=True)
        
        print("Test Output:")
        print("-" * 30)
        print(result.stdout)
        
        if result.stderr:
            print("Errors:")
            print("-" * 30)
            print(result.stderr)
        
        print(f"\nTest completed with exit code: {result.returncode}")
        print("✅ All tests passed!" if result.returncode == 0 else "❌ Some tests failed!")
        
        return result.returncode == 0
        
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return False

if __name__ == "__main__":
    success = run_tests()
    sys.exit(0 if success else 1)