# Multi-Provider-AI-Chatbot

A Python-based CLI chatbot that integrates multiple AI providers with an automatic fallback system.  
The chatbot uses OpenAI as the primary provider, falls back to Anthropic Claude if OpenAI fails, and finally uses Google Gemini if both previous providers are unavailable.

This project is designed as a simple but practical example of how to build a resilient AI application that can continue operating even when one provider fails due to API errors, rate limits, connectivity issues, or service interruptions.

---

## Features

- Multi-provider AI integration:
  - OpenAI
  - Anthropic Claude
  - Google Gemini
- Automatic fallback logic:
  - OpenAI → Anthropic → Google Gemini
- Streaming responses from each provider
- In-memory conversation history
- CLI-based interactive chat
- Clean modular architecture
- Environment-based API key management
- Basic error handling for provider failures

---

## Project Structure

```text
ai-fallback-chatbot/
├── main.py
├── providers/
│   ├── __init__.py
│   ├── openai_provider.py
│   ├── anthropic_provider.py
│   └── gemini_provider.py
├── core/
│   ├── __init__.py
│   ├── chatbot.py
│   └── conversation.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

## Instalation

```bash
pip install -r requirements.txt