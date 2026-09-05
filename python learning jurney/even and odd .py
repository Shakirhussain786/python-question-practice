def even_and_odd():
    num =int(input("enter a num : ")) 
    if num % 2 == 0:
        print("num is even :")
    else:
        print("num is odd :")
        return num 
        
sum = even_and_odd()       
print(sum)   