import os
from google import genai
from dotenv import load_dotenv


# .env file se variables ko load karna
load_dotenv()




# os.environ ke zariye secure tarike se API key fetch karna
api_key = os.getenv("GEMINI_API_KEY")


# GenAI client ko initialize karna
client = genai.Client(api_key=api_key)


chat = client.chats.create(model="gemini-3.5-flash")


print("Chatbot ready! (Type 'quit' to exit)")


while True:
    user_input = input("You: ")

    if not user_input.strip():
        print("Please type something")
        continue

    if user_input.lower() == "quit":
        break

    try:
        response = chat.send_message(user_input)
        print(f"AI: {response.text}")

    except Exception as e:
        print(f"An error has occurred: {e}")