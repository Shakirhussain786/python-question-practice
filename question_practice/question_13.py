# bubble sorting algoritham 


numbers = [1,3,4,2,5,6,7,9,8] 

n = len(numbers) # length of element in list = 8

for i in range(n - 1):
    ok = True
    for j in range(n - 1 - i):
        if numbers[i] > numbers[j+1]:
            numbers[i],numbers[j+1] = numbers[j+1],numbers[i]
            ok = False
    if ok:
        break

print(numbers)

