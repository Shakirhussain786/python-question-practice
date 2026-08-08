#we have to check a list is an ascending/decending order or not
#
numbers = [10,20,30,40,50,60,70,80,90]

check_ascending = True

for i in range(len(numbers) -1):
    if numbers[i] > numbers[i + 1]:#it will check his next index is greaterthan or not
        check_ascending = False
        break

if check_ascending:
    print("list is an ascending order...")
else:
    print("list is not an ascending order...!")

#this one is checking for decending order            
numbers = [90,80,70,60,50,40,30,20,10]

check_decending = True

for i in range(len(numbers) -1):
    if numbers[i] < numbers[i + 1]:
        check_decending = False
        break

if check_decending:
    print("list is an decending order...")
else:
    print("list is not an decending order...!")

                                #question 2 solved
                                #CodeWithShakir
