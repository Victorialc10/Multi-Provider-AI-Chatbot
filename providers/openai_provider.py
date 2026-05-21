import os
from openai import OpenAI


class OpenAIProvider:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o"

    def generate_response(self, conversation):
        messages = conversation.get_history()

        stream = self.client.responses.create(
            model=self.model,
            input=messages,
            stream=True
        )

        full_response = ""

        for event in stream:
            if event.type == "response.output_text.delta":
                text = event.delta
                print(text, end="", flush=True)
                full_response += text

        print()
        return full_response