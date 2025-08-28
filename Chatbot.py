from Chatbot_API import API_Key
from decouple import config

OpenAI_API_Key = config('OpenAI_API_Key')

client_key = API_Key(Api_key= OpenAI_API_Key)

messages = [
    {'role': 'system', 'content': 'You are helper to Mukuru clients. **You speak only on Mukuru services and provide assistance to users.**'}
    ]

def message_adding(role, content):
    messages.append({"role": role, "content": content})


quest= input("Hi! I am KuruTsala. Your friendly helper. How can I assist you today?\n\nUser:")

while True:
    if quest.lower == "exit":
        print("Thank you. Have a great day!")
        break
    else:
        message_adding("User", quest)
        response = client_key.chat.completions.create(
            model = "gpt-4.1",
            messages = messages
        )
        print(f"\nKuruTsala: {response.choices[0].message.content}")
        message_adding("assistant", response.choices[0].message.content)
        quest = input("\nUser: ")
