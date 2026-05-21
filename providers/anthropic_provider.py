import os
import anthropic


class AnthropicProvider:
    def __init__(self):
        self.client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        self.model = "claude-3-5-haiku-latest"

    def generate_response(self, conversation):
        messages = conversation.get_history()

        stream = self.client.messages.stream(
            model=self.model,
            max_tokens=1024,
            messages=messages
        )

        full_response = ""

        with stream as response_stream:
            for text in response_stream.text_stream:
                print(text, end="", flush=True)
                full_response += text

        print()
        return full_response