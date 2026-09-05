#Quiz Q/A simple game
Score = 0

print("Q1 : is Antertica Hot or Cold place?")
answer1 = input()
if answer1 == ("Cold")or("cold"):
    print("Correct answer ✅")
    Score += 1
else:
    print("incorrect answer❌")
    print("the correct answer is Cold ✅")
        
    
print("Q2 : how many alphabet in English language?")
answer2 = input()
if answer2 == "26":
    print("Correct answer ✅")
    Score += 1
else:
    print("incorrect answer❌")    
    print("the correct answer is 26 ✅")
            
            
            
print(f"Your total score is {Score}/2")    