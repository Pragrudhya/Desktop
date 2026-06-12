def chatbot():
    print("Welcome to Chatbot")
    print("Instructions: Type your message below. Type 'exit' or 'bye' to stop the chat.\n")
    while True:
        user=input("You: ").lower().strip()
        if user in ["bye", "exit", "quit", "goodbye"]:
            print("Chatbot: Goodbye! Have a wonderful day ahead!")
            break
        elif "hello" in user or "hi" in user:
            print("Chatbot: Hello there! How can I help you with your tasks today?")
        elif "your name" in user or "who are you" in user:
            print("Chatbot: I am the official CodeAlpha Python Chatbot utility.")
        elif "how are you" in user:
            print("Chatbot: As a Python script, I don't have feelings, but my processes are running at 100% efficiency!")
        elif "help" in user:
            print("Chatbot: Sure! You can ask me about 'python', 'your name', or say 'hi'.") 
        else:
            print("Chatbot: I'm sorry, I am a simple rule-based bot and don't quite understand that. Try asking 'help'!")

if __name__ == "__main__":
    chatbot()
