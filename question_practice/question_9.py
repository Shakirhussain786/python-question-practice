#find the 2nd largest num in a lsit

#first method

marks = [60,50,40,30,20,10,70] #TARGET ==> 60   
result = sorted(marks)
print(result[-2])




#second method
marks = [10,20,30,40,50,60,70] #TARGET ==> 60   

largest = 0
second_largest = 0

for mark in marks:
    if mark > largest:
        second_largest = largest
        largest = mark
        
    elif mark > second_largest and mark != largest:
        second_largest = mark

print(second_largest)
print(marks).lower()
       #code with shakir

