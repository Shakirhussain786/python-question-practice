#age checker
a = 0
while a != 1:
    try:
       user = int(input("how many times you want to ask:")) 
       a += 1
    except ValueError:
        print("enter only num:")    
        a += 1
for i in range(user):
    try:
        age = int(input("enter your age:")) 
        if age <= 0:
            print("Invalid age error")
        elif age >= 100:
            print("human age error")  
        elif age == 18:
            print("Nice,recently adult you are")
        elif age < 18:
            print("You are kid")
        elif age > 18:
            print("You are mature")
    except ValueError:
        print("please enter your valid age")
        continue  