p1 =input("enter your password:")
password = ("Shakir1234")
while p1 != password:
    print("Wrong password ")
    p1 =input("enter your password:")
    if p1 == password:
        print("Correct✅")
        break