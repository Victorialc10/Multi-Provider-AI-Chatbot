class Conversation:
    def __init__(self):
        self.messages = []

    def add_user_message(self, content: str):
        self.messages.append({
            "role": "user",
            "content": content
        })

    def add_assistant_message(self, content: str):
        self.messages.append({
            "role": "assistant",
            "content": content
        })

    def get_history(self):
        return self.messages

    def format_for_text_prompt(self):
        text = ""

        for message in self.messages:
            role = message["role"]
            content = message["content"]
            text += f"{role}: {content}\n"

        return text