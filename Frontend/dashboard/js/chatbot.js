document.addEventListener('DOMContentLoaded', () => {
    const responses = {
        initial: "Hi! I'm KuruTsala, your loyalty assistant. How can I help you today?",
        help: "You can earn Kurus by sending money, referring friends, or completing challenges. Check the 'Earn' page for more!",
        balance: `Your current balance is ${userData.kurus.toLocaleString()} Kurus. Keep it up!`
    };

    // --- DOM Selections ---
    const chatbotIcon = document.getElementById('kurutsala-chatbot');
    const chatWindow = document.getElementById('kurutsala-chat-window');
    const closeBtn = document.getElementById('chat-close-btn');
    const chatBody = document.getElementById('chat-body');
    const optionButtons = document.querySelectorAll('.chat-option-btn');

    // --- Functions ---
    const openChat = () => {
        chatWindow.classList.remove('hidden');
    };

    const closeChat = () => {
        chatWindow.classList.add('hidden');
    };

    const addMessage = (text, sender) => {
        const messageDiv = document.createElement('div');
        messageDiv.className = `chat-message ${sender}`;
        messageDiv.textContent = text;
        chatBody.appendChild(messageDiv);
        // Scroll to the bottom to show the latest message
        chatBody.scrollTop = chatBody.scrollHeight;
    };

    const handleOptionClick = (event) => {
        const button = event.currentTarget;
        const responseKey = button.getAttribute('data-response-key');
        const userMessage = button.textContent;

        addMessage(userMessage, 'user');

        optionButtons.forEach(btn => btn.disabled = true);
        
        setTimeout(() => {
            const botResponse = responses[responseKey];
            addMessage(botResponse, 'bot')
            optionButtons.forEach(btn => btn.disabled = false);
        }, 800);
    };

    addMessage(responses.initial, 'bot');

    chatbotIcon.addEventListener('click', () => {
        if (chatWindow.classList.contains('hidden')) {
            openChat();
        } else {
            closeChat();
        }
    });

    closeBtn.addEventListener('click', closeChat);

    optionButtons.forEach(button => {
        button.addEventListener('click', handleOptionClick);
    });
});