#table using while loop
n =int(input("enter a num : ")) 
i =1
while i <= 10:
    print(n,"×",i,"=",n*i)
    i += 1
#table using for loop   
n =int(input("enter a num : ")) 
for i in range(1,11):
    print(n,"×",i,"=",n*i)