const chatBox = document.getElementById('chat-box');
const messageInput = document.getElementById('message-input');
const sendButton = document.getElementById('send-button');

function addMessage(message, isUser = false) {
    const msgDiv = document.createElement('div');
    msgDiv.className = isUser ? 'user-message' : 'bot-message';
    msgDiv.textContent = message;
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function showError(message) {
    const error = document.createElement('div');
    error.style.color = 'red';
    error.textContent = message;
    chatBox.appendChild(error);
}

async function sendMessage() {
    const message = messageInput.value.trim();
    if (!message) return;

    addMessage(message, true);
    messageInput.value = '';

    try {
        const response = await fetch('/chat', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ user_id: userId, message })
        });

        const data = await response.json();

        if (data.success) {
            addMessage(data.response);
        } else {
            showError(data.error || 'Unknown error');
        }
    } catch (error) {
        showError('Sorry, I\'m having connection issues.');
        console.error('Chat error:', error);
    }
}

sendButton.addEventListener('click', sendMessage);

messageInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});
