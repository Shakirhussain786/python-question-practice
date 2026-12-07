# # so the question is make a list and write a progrram that extract
# #  two even num and two odd odd num from the given list and add it to anathor list

# #example list = [1,2,3,4,5,6,7,8,9]
# #output --> solved = [2,4,1,3,6,8,5,7]

# given_list = [1,2,3,4,5,6,7,8,9]

# even_num = []
# odd_num = []
# solved = []

# for num in given_list:
#     count = 0
#     if num %2 == 0:
#         even_num.append(num)
#     else:
#         odd_num.append(num)

#     count += 1

#     if count >= 2:
#         for i in even_num:
#             solved.append(i)
#         for i in odd_num:
#             solved.append(i)
        
#         count = 0

# print("before list --> ",given_list)
# print("after list --> ",solved)


given_list = [1,2,3,4,5,6,7,8,9]

def two_even_two_odd(given_list):
    list_range = len(given_list)
    condition = False

    if given_list is isinstance:
        condition = True
    else:
        print("please given a valid list to function --> !!!")

    if list_range < 4:
        print("list range must be greater than 4 --> !!!")
    