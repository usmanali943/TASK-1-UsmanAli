import os
from google import genai
from dotenv import load_dotenv


# Load environment variables from the .env file
load_dotenv()


# Fetch the Gemini API key securely from system environment variables
api_key = os.getenv("GEMINI_API_KEY")


# Initialize the Google GenAI client with the provided API key
client = genai.Client(api_key=api_key)


# Start a new chat session with the Gemini model
chat = client.chats.create(model="gemini-2.5-flash")


print("Chatbot ready! (Type 'quit' to exit)")


while True:
    # Receive input from the user via the terminal
    user_input = input("You: ")

    # Prompt again if the input is empty
    if not user_input.strip():
        print("Please type something")
        continue

    # Exit the loop if the user types 'quit'
    if user_input.lower() == "quit":
        break

    try:
        # Send user input to the chat model and print the response
        response = chat.send_message(user_input)
        print(f"AI: {response.text}")

    # Catch and handle any errors that occur during execution
    except Exception as e:
        print(f"An error has occurred: {e}")