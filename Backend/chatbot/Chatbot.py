# Chatbot.py

# Import the API key from a separate file
from Chatbot_API import API_Key
from openai import OpenAI

# Initialize the OpenAI client with your API key
client_key = OpenAI(api_key=API_Key)

# Initial system message to set the behavior of the assistant
messages = [
    {
        'role': 'system',
        'content': 'You are a helper to Mukuru clients. **You speak only on Mukuru services and provide assistance to users.** Be extremely friendly.'
    }
]

def message_adding(role, content):
    """
    Adds a message to the conversation history.
    :param role: 'user' or 'assistant'
    :param content: The message content
    """
    messages.append({"role": role, "content": content})

# Initial greeting
quest = input("Hi! I am KuruTsala. Your friendly assistant. How can I assist you today?\n\nUser: ")

# Main chat loop
while True:
    if quest.lower() == "exit":
        print("Thank you. Have a great day!")
        break
    else:
        # Add user message to history
        message_adding("user", quest)

        # Get response from OpenAI
        response = client_key.chat.completions.create(
            model="gpt-4",  # Note: You wrote "gpt-4.1" — correct model name is "gpt-4" or "gpt-4-turbo"
            messages=messages
        )

        # Extract and print assistant's reply
        reply = response.choices[0].message.content
        print(f"\nKuruTsala: {reply}")

        # Add assistant reply to history
        message_adding("assistant", reply)

        # Prompt for next user input
        quest = input("\nUser: ")