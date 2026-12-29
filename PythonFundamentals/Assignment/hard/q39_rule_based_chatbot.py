# ============================================================
# Question 39 | Hard
# Topic: Functions, loops, and conditions
# ============================================================
#
# Question:
# Build a command-line chatbot. Keep asking for input until the user types bye. Rules: if the message contains hello or hi, reply Hello! How can I help you? If it contains python, reply Python is a programming language. If it contains genai, reply GenAI is used to generate new content. If it contains bye, reply Goodbye! Have a great day. Otherwise reply Sorry, I don't understand that. Convert the user message to lowercase before checking.
#
# Input:
# hello
# python
# java
# bye
#
# Output:
# Welcome to Python Chatbot!
# Type 'bye' to exit.
# You: hello
# Bot: Hello! How can I help you?
# You: python
# Bot: Python is a programming language.
# You: java
# Bot: Sorry, I don't understand that.
# You: bye
# Bot: Goodbye! Have a great day.
#
# ============================================================
#
# Complete:
# 1. The function / class below
# 2. The Main class below
#
# ============================================================

def chatbot_response(user_input):
    # Return the chatbot reply for user_input.
    if "hello" in user_input.lower():
        return "Hello! How can I help you?"
    elif "python" in user_input.lower():
        return "Python is a programming language."
    elif "bye" in user_input.lower():
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that."

    
    
    pass


class Main:
    def run(self):
        # Print the welcome lines, loop until bye, print each bot reply.
        print("Welcome to Python Chatbot!")
        print("Type 'bye' to exit.")
        while True:
            user_input=input("You: ")
            ans=chatbot_response(user_input)
            print(f"bot: {ans}")
            if user_input=="bye":
                break;
        pass


if __name__ == "__main__":
    Main().run()
