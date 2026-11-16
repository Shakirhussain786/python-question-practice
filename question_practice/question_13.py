# sorting algoritham 


mylist = [1,3,4,2,5,6,7,9,8]

sort_list = [1]

for i in range(len(mylist) - 1):
    for n1 in mylist:
        for n2 in sort_list:
            if n1 < n2 :
                index = sort_list[0]
                sort_list.append(sort_list[index - 1])
            elif n1 > n2 :
                index = sort_list[0]
                sort_list.append(n1) 

print(sort_list)