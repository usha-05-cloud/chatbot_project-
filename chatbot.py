import nltk
import ssl

# Fix SSL issue
ssl._create_default_https_context = ssl._create_unverified_context

# Download data
nltk.download('punkt')
nltk.download('wordnet')
import nltk
import random

# Simple predefined responses
responses = {
    "hello": "Hi!",
    "hi": "Hello!",
    "how are you": "I am fine, thank you!",
    "what is your name": "My name is ChatBot",
    "bye": "Goodbye!"
}

print("ChatBot: Hello! Type 'bye' to exit")

while True:
    user_input = input("You: ").lower()

    if user_input == "bye":
        print("ChatBot:", responses["bye"])
        break
    elif user_input in responses:
        print("ChatBot:", responses[user_input])
    else:
        print("ChatBot: Sorry, I don't understand")
        responses = {
    "hello": "Hi!",
    "hi": "Hello!",
    "how are you": "I am fine!",
    "what is ai": "AI means Artificial Intelligence",
    "what is python": "Python is a programming language",
    "bye": "Goodbye!"
}