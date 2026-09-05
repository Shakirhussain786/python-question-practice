#count a frequence of each character in a string 

text = "asdfghjkxcvbnsdfg"

count = {}

for i in text:
    if i not in count:
        count[i] = 1
    elif i in count:
        count[i] += 1

for key,value in count.items():
    print(key,":",value)

                    #question 8 solved
                    #CodeWithShakir

