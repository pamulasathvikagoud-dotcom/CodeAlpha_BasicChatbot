print("🤖 Chatbot Started!")
print("Type 'bye' to exit.\n")

while True:
    msg = input("You: ").lower()

    if msg == "hello":
        print("Bot: Hi!")
    elif msg == "how are you":
        print("Bot: I am fine, thanks!")
    elif msg == "bye":
        print("Bot: Goodbye!")
        break
    else:
        print("Bot: Sorry, I don't understand.")