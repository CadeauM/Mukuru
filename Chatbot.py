from Chatbot_API import API_Key
from openai import OpenAI

client_key = OpenAI(api_key=API_Key)

messages = [
    {'role': 'system', 'content': 'You are helper to Mukuru clients. **You speak only on Mukuru services and provide assistance to users.** Be extremely friendly.'}
    ]

def message_adding(role, content):
    messages.append({"role": role, "content": content})


quest= input("Hi! I am KuruTsala. Your friendly assistant. How can I assist you today?\n\nUser: ")

while True:
    if quest.lower() == "exit":
        print("Thank you. Have a great day!")
        break
    else:
        message_adding("user", quest)
        response = client_key.chat.completions.create(
            model = "gpt-4.1",
            messages = messages
        )
        print(f"\nKuruTsala: {response.choices[0].message.content}")
        message_adding("assistant", response.choices[0].message.content)
        quest = input("\nUser: ")
