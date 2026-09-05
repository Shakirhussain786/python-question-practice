#Simple Chatbot
responses = {
    "hi": "Hi there", 
    "hello": "hello! how can I help you", 
    "how are you" : "I am just a chatbot but I am good", 
    "bye" : "good bye! Nice to meet you", 
    "what is your name" : "I am chatbot ai "
}
def chat_bot():
    while True:
        user_input = input("you:").lower()
        if user_input == "exit":
            print("Good Bye !")
            break
        response = responses.get(user_input,"Sorry I don't understand!")
        print(f"chatbot:{response} ")
chat_bot()        