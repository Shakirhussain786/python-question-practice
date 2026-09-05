sentence =input("enter your words = ") 
words = sentence.split()
for word in words:
    i = len(word) -1 #i mean index
    while i >= 0:
        print(word[i],end= " ") 
        i -= 1
        print(end=" ")