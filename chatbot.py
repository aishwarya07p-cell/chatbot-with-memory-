from google import genai
from google.genai import types

import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MAX_HISTORY = 20  # keeps the last 20 messages (10 exchanges)
history = []  # our own manual memory array

def trim_history():
    global history
    if len(history) > MAX_HISTORY:
        history = history[-MAX_HISTORY:]

print("Chatbot ready. Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() == "quit":
        break

    if not user_input:
        print("Please type something.")
        continue

    # Step 1: append user message
    history.append(types.Content(role="user", parts=[types.Part(text=user_input)]))

    # Step 2: send full history to the model
    response = client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=history
    )

    # Step 3: append model's reply
    history.append(types.Content(role="model", parts=[types.Part(text=response.text)]))

    # Step 4: prune if too long
    trim_history()

    print(f"Bot: {response.text}\n")