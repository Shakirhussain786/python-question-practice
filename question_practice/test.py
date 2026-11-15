mylist = [3,4]

sort_list = [1]
for i in range(len(mylist) - 1):
    for n in mylist:
        for num in sort_list:
            if n > num: 
                index = sort_list[n]
                sort_list.append(sort_list[index - 1])
                print("Added")
            else:
                sort_list.append(n)

print(sort_list)
