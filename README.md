# Custom AI Chatbot with Memory

A terminal-based conversational AI chatbot built using Google's Gemini API. Unlike a basic API call, this chatbot maintains conversation history across a session — meaning it actually remembers earlier context (like your name) even after several exchanges, instead of treating every message as isolated.

## Features
- Connects to Gemini 3.1 Flash-Lite via the official Google GenAI SDK
- Maintains a manually built in-memory conversation history array (not relying on SDK shortcuts)
- Implements a sliding window (FIFO) to prune old messages and prevent context/token overflow on long conversations
- Input validation to block empty or whitespace-only messages
- API key secured via environment variables (`.env`), never hardcoded in source

## Tech Stack
- Python
- Google GenAI SDK (`google-genai`)
- python-dotenv

## How It Works
Each turn:
1. The user's message is appended to a history list
2. The full history is sent to the model, giving it complete conversational context
3. The model's reply is appended back to that same history
4. Once history exceeds 20 messages, the oldest entries are dropped (sliding window) to stay within token limits

## Setup

1. Clone this repository
2. Install dependencies:
   ```bash
   pip install google-genai python-dotenv
