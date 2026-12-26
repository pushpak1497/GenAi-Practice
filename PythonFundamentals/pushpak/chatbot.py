def chatbot_response(user_input):
    user_input = user_input.lower()
    if user_input=="hello" or user_input=="hi":
        return "Hello! How can I help you?"
    elif user_input=="python":
        return "Python is a programming language."
    elif user_input=="genai":
        return "GenAI is used to generate new content."
    elif user_input=="bye":
        return "Goodbye! Have a great day."
    return "Sorry, I don't understand that."


print("Welcome to Python Chatbot!")
print("Type 'bye' to exit.")

while True:
    question = input("You: ")
    answer = chatbot_response(question)
    print("Bot:", answer)
    if "bye" in question.lower():
        break