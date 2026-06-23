import datetime
import time

presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11 :
    print("gooed Morning")
elif 11 <= presentHour <= 17 :
    print("Good Afternoon")
elif 17 <= presentHour <= 20 :
    print("good Evening")
else :
    print("Good Ningt")
    

# [dictionary of responses]
userQuestions = {
    "hello" : "Hi, welcome. How can i help you?",
    "how are you" : "I am very fine. Thank you",
    "who are you" : "I am a smart chatbot which help you with your questions",
    "motivational quote": "The only way to do great work is to love what you do.",
    "what is function" : "a function is a reusable block of code designed to perform a specific task.",
    "how is the weather" : "I'm a computer program, so I don't experience weather, but I hope it's lovely where you are!",
    "what is your name" : "I am your Chat Buddy, a simple Python-based chatbot.",
    "thank you" : "You are very welcome! Happy to help.",
    "good morning" : "Good morning! How can I make your day better?",
    "what can you do" : "I can answer basic questions, provide quotes, and chat with you. Try asking me for a motivational quote!",
    "what is a loop" : "A loop is a programming structure that repeats a block of code multiple times.",
    "what is a variable" : "A variable is like a container used to store data values in a program.",
    "what is python" : "Python is a popular, high-level programming language known for its readability and versatility.",
    "define list" : "A list is a data structure in Python that can store multiple items in a single variable."
}

# Function to give answer to the user
def chatBotReponse(question):
    question = question.lower()
    for item in userQuestions:
        if item in question:
            return userQuestions[item]
    
    # This return only runs if the loop finishes without finding a match
    return "i can't find the answer, i am still in learning period."

# Take user input 
print("Hello! I am Your chat buddy")
print("What are we doing today")

while True:
    userInput = input("\nAsk your question: ")
    
    if userInput.lower() == "bye":
        print("Goodbye!")
        break
        
    reply = chatBotReponse(userInput)
    print("Your answer:", reply)