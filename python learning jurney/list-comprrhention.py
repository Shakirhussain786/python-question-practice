'''
number = [1,2,3,4,5,6,7,8,9]

sq = []
for n in number:
    sq.append(n **2)
print(sq)   

sq = [n **2 for n in number]
print(sq) 
'''
'''

name = ["ali","yasir","shahid"]

upper = [n.upper() for n in name]
print(upper)


name = ["ali","yasir","shahid"]

upper = [len(name) for n in name]
print(upper)

number = [1,2,3,4,5,6,7,8,9]
even = [n for n in number if n % 2 == 0]

print(even)

text = "A12DHJG46CJJ8"
number = [t for t in text if t.isdigit()]
print(number)



number = range(1,11)

result = [n for n in number if n%2 == 0]
print(result)
marks = [30,58,29,60,37,40,50,70,90,80]

status = [ "pass"if m >= 40 else "fail" for m in marks]

print(status)       

matrix = [
    [1,2,3], 
    [4,5,6], 
    [7,8,9]
]

list = []
for row in matrix:
    for n in row:
        list.append(n)
print(list)        
'''
matrix = [
    [1,2,3], 
    [4,5,6], 
    [7,8,9]
]

list = [n for row in matrix for n in row ]
print(list)