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
            
    
    return mylist



def bubble_sort_by_descending_order(mylist): #nums = [2,4,3,1]
    n = len(mylist)

    for i in range(n - 1):
        count = 0
        for j in range( n - 1):
            if mylist[j] < mylist[ j + 1]:
                mylist[j] , mylist[ j+ 1] = mylist[ j + 1] , mylist[j]
                count += 1
            else:
                count += 1
            
    
    return mylist

nums2 = [2,4,3,1]
print(f"\n  My Orignal list:",nums2)
print(f"\n Sort by Ascending order --> :",bubble_sort(nums2))
print(f" Sort by Decending order --> :",bubble_sort_by_descending_order(nums2))
print()