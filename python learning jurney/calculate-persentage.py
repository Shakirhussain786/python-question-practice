#capculate marks

def marks():
    total_num = int(input("enter total marks:")) 
    p =int(input("\nenter your Physic Mark's:")) 
    c =int(input("enter your Computer Mark's:")) 
    m =int(input("enter your Math Mark's:")) 
    e =int(input("enter your English Mark's:")) 
    u =int(input("enter your Urdu Mark's:")) 
    ps =int(input("enter your pak-study Mark's:")) 
    
    Sum = p+c+m+e+u+ps
    percentage = Sum / total_num * 100
    
    print(f"total mark = {total_num}")
    print(f"obtain marks = {Sum}")
    print(f"Percentage = {percentage}")

print("Calculate your percentage")    
student1 = marks();