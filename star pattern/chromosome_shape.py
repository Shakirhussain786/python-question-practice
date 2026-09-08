# chromosome shape Pattren prenting

for i in range(4):
    for j in range(4):
        if (i == j )    or \
           (i + j == 3) or \
           (i + j == 3):
            print("*",end="")
        else:
            print(" ",end="")
    print("")
        