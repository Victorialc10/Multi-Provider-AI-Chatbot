import os
from google import genai


class GeminiProvider:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
        self.model = "gemini-2.5-flash"

    def generate_response(self, conversation):
        prompt = conversation.format_for_text_prompt()

        stream = self.client.models.generate_content_stream(
            model=self.model,
            contents=prompt
        )

        full_response = ""

        for chunk in stream:
            if chunk.text:
                print(chunk.text, end="", flush=True)
                full_response += chunk.text

        print()
        return full_response