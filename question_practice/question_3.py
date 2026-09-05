#calculate sum and average until user not enter 0 
total = 0
count = 0

while True:
    try:
        num = int(input("Enetr a number:"))
        
        if num == 0:
            break
        
        total = total + num
        count = count + 1
    except ValueError:
        print("enter only numbers...!")
        continue


average = total / count

print("sum =",total)
print("count value =",count)
print("average =",average)

                            #question 3 solved
                            #CodeWithShakir