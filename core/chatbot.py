from core.conversation import Conversation
from providers.openai_provider import OpenAIProvider
from providers.anthropic_provider import AnthropicProvider
from providers.gemini_provider import GeminiProvider


class Chatbot:
    def __init__(self):
        self.conversation = Conversation()

        self.providers = [
            ("OpenAI", OpenAIProvider()),
            ("Anthropic", AnthropicProvider()),
            ("Google Gemini", GeminiProvider())
        ]

        self.fallback_response = (
            "Lo siento, ahora mismo no hay ningún proveedor de IA disponible. "
            "Inténtalo de nuevo más tarde."
        )

    def ask(self, user_message: str):
        self.conversation.add_user_message(user_message)

        for provider_name, provider in self.providers:
            try:
                print(f"\nUsando proveedor: {provider_name}")
                assistant_response = provider.generate_response(self.conversation)

                if assistant_response.strip():
                    self.conversation.add_assistant_message(assistant_response)
                    return assistant_response

                raise Exception("Respuesta vacía del proveedor")

            except Exception as error:
                print(f"Error con {provider_name}: {error}")
                print("Probando siguiente proveedor...")

        self.conversation.add_assistant_message(self.fallback_response)
        print(self.fallback_response)
        return self.fallback_response