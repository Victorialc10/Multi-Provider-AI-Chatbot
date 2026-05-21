from dotenv import load_dotenv
from core.chatbot import Chatbot


def main():
    load_dotenv()

    chatbot = Chatbot()

    print("Chatbot iniciado.")
    print("Escribe /salir para terminar.\n")

    while True:
        user_input = input("Tú: ")

        if user_input.lower().strip() == "/salir":
            print("Chat finalizado.")
            break

        if user_input.strip() == "":
            print("Escribe un mensaje válido.")
            continue

        chatbot.ask(user_input)


if __name__ == "__main__":
    main()