"""Console interface for the chatbot.  Run:  python cli.py"""

from chatbot import ChatBot

EXIT_WORDS = {"exit", "quit", "bye", "goodbye"}


def main() -> None:
    bot = ChatBot()
    print("Aria - customer support bot. Type 'exit' to quit.\n")
    try:
        while True:
            message = input("You: ").strip()
            if not message:
                continue
            reply = bot.respond(message)
            print(f"Aria: {reply.text}\n")
            if message.lower() in EXIT_WORDS or reply.intent == "goodbye":
                break
    except (KeyboardInterrupt, EOFError):
        print()
    finally:
        path = bot.save_log()
        if path:
            print(f"Conversation saved to {path}")


if __name__ == "__main__":
    main()
