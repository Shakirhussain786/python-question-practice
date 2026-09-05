'''data = {
    1: False,
    2: False
}

op = 2

for i in data:
    if op in data and data[i] == False:
        pass
    else:
        print("this option is already opened")
'''
rows = 5
for i in range(rows,0,-1):
    print(" "*(rows - i),end="")
    print("*"*i)
