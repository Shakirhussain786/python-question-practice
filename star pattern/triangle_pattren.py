rows = [1,3,5,7,9]
cols = [2,3,4,5,10]

for row in rows:
    for col in cols:
        if row == col:
            print("*")

        else:
            print(" ")