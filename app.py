from flask import Flask, request, jsonify, render_template
import logging
import uuid

app = Flask(__name__)

# Setup logging
logging.basicConfig(level=logging.DEBUG)

# In-memory memory store (temporary; not persistent)
user_memories = {}

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.get_json()
        user_id = data.get('user_id') or str(uuid.uuid4())
        message = data.get('message')

        if not user_id or not message:
            return jsonify({'success': False, 'error': 'Missing user ID or message'}), 400

        # Store memory (simulated long-term memory)
        if user_id not in user_memories:
            user_memories[user_id] = []

        user_memories[user_id].append(message)

        # Simulate memory-based reply
        response = f"Hi! What's new with you? Good to chat with you again! How's your {message.split()[-1]} going? 😊"

        return jsonify({
            'success': True,
            'response': response,
            'memories_used': len(user_memories[user_id]),
            'session_length': len(user_memories[user_id])
        })

    except Exception as e:
        logging.error("Error in /chat: %s", str(e))
        return jsonify({'success': False, 'error': 'Internal server error'})

if __name__ == '__main__':
    app.run(debug=True)
