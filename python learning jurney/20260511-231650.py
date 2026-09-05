#Creating mini ai chatbot
reply = {
    "hi": "Hi user what are you doing", 
    "your name": "it's me Your balti-ai\nand how can i help you", 
    "age" : "😅 I am ai not human", 
    "thanks": "welcome want to ask anything?", 
    "no" : "Okay feel free to ask you can ask with me. "
}
play = True
while play == True:
    try:
        you = input("you:").lower()
    except ValueError:
        print("type only text!...")
        continue
        
    if "hi" in reply:
        print("Ai:",reply.get(you))
    elif "your name" in reply:
        print("Ai:",reply.get(you))
                    
            
    elif you == "bye":
        print("Ai:bye nice to see you ❤👋")
        play = False
    else:
        print("Ai:Sorry I am not understand!")    