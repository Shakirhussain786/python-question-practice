# # insertion sort method

# def insertion_method(mylist):
#     l = len(mylist)

#     for i in range( l - 1):
#         start = True
#         for j in range(l - 1 - i):
#             if mylist[i] > mylist[j+1]:
#                 mylist[i] , mylist[j+1] = mylist[j+1] , mylist[i]
#                 start = False

#         if start:
#             print(mylist)
#             break
#     print(mylist)
            

def bubble_sort(mylist): #nums = [2,4,3,1]
    n = len(mylist)

    for i in range(n - 1):
        count = 0
        for j in range( n - 1):
            if mylist[j] > mylist[ j + 1]:
                mylist[j] , mylist[ j+ 1] = mylist[ j + 1] , mylist[j]
                count += 1
            else:
                count += 1
            
    
    print("sorted:",mylist)
nums = [2,4,3,1]
bubble_sort(nums)
            