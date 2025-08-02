from chatbot.chain import conversation
import os

LOG_FILE = "logs/chat.log"

# Make sure logs folder exists
os.makedirs("logs", exist_ok=True)

print("🤖 Chatbot is ready! Type 'exit' to quit.\n")

while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("Goodbye! 👋")
        break

    # Get response from chatbot
    response = conversation.run(user_input)
    print("Bot:", response)

    # Save to chat log
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"You: {user_input}\nBot: {response}\n")
