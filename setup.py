"""
Setup script for the conversational chatbot
Run: python setup.py
"""

import os
import subprocess
import sys

def install_requirements():
    """Install required packages"""
    requirements = [
        "flask==3.0.0",
        "google-generativeai==0.3.2",
        "pymongo==4.6.0",
        "redis==5.0.1",
        "python-dotenv==1.0.0",
        "flask-cors==4.0.0",
        "requests==2.31.0"
    ]
    
    print("📦 Installing required packages...")
    for package in requirements:
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package])
            print(f"✅ Installed {package}")
        except subprocess.CalledProcessError:
            print(f"❌ Failed to install {package}")

def create_env_file():
    """Create .env file template"""
    env_content = """# Gemini API Configuration
GEMINI_API_KEY=your_gemini_api_key_here

# Database Configuration
MONGODB_URI=mongodb://localhost:27017/
REDIS_URL=redis://localhost:6379

# Flask Configuration
FLASK_SECRET_KEY=your_secret_key_here_change_this_in_production
"""
    
    if not os.path.exists('.env'):
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Created .env file template")
        print("🔑 Please update .env with your actual API keys")
    else:
        print("📄 .env file already exists")

def setup_directories():
    """Create necessary directories"""
    directories = ['logs', 'data', 'static', 'templates']
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"📁 Created directory: {directory}")

def main():
    print("🚀 Setting up Conversational AI Chatbot...\n")
    
    install_requirements()
    print()
    
    create_env_file()
    print()
    
    setup_directories()
    print()
    
    print("✅ Setup complete!")
    print("\n📋 Next steps:")
    print("1. Update .env file with your Gemini API key")
    print("2. Start MongoDB and Redis services")
    print("3. Run: python app.py")
    print("4. Open http://localhost:5000 in your browser")

if __name__ == "__main__":
    main()