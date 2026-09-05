# day 99 learning filter function and map
'''
numbers = [1,2,3,4,5,6,7,8]

def even(n):
    return n % 2 != 0

result = filter(even,numbers) 
print(list(result)) # list() this methofd is use to convert result into a function


ages = [12,14,15,19,20,22]

result = filter(lambda age: age > 18,ages)
print(list(result))

words = ["cat","dog","elephent","loin"]

result = filter(lambda wor:len(wor) > 3,words) # prent only the words that lenth is more than 3
print(list(result))


#email formating 

emails = [
    "shahid@gmail.com",
    "rahol",
    "ahmad234"
    "ali3333@gmail.com"
]

result = filter(lambda eml: "@" in eml,emails)
print(list(result))



# salary checker for bounes

salary = [10000 , 20000 , 3000 ,40000 , 50000]

eligible = filter(lambda sal: sal >= 30000,salary)


bounes = map(lambda elig: elig + 5000,eligible)
print(list(bounes))

# lambda function

sqr = lambda x :x**x
print(sqr(4))

add = lambda x,y:x+y
print(add(2,4))



students = [("ahmad",18),("shakir",48),("muhammad",98),("fatima",78),("kalvin",38),("rohit",63)]

students.sort(key=lambda srt:srt[1])# this method is use for sort according to index due to this method

print(students)



# MAP FUNCTION

numbers = [1,2,3,4,5,6]

result = list(map(lambda x: x**2,numbers))
print(result)

#same work with list comprehension
numbers = [1,2,3,4,5,6]
nums = [n**2 for n in numbers]
print(nums)

# reduce() function

numbers = [1,2,3,4,5,6]

def prod(n):
    p = 1
    for e in n:
        p = p*e

    return p

print(prod(numbers))


from functools import reduce # this is module to use reduce function it is must to import 

numbers = [1,2,3,4]
product = reduce(lambda a,b: a*b,numbers)
#reduce is different than other
# 1 iteration a=1 and b=2 and lambda fuction apply and store output in reduce memorey like [6]
#but 2nd iteration a=3 and b=3 matlab jo value store hua tha wo ab a main pass hoga or next index ka jo value phly
#use nahi hua tha wo ab use hoga same method last tak chalyga

print(product)

from functools import reduce # use for summ
numbers = [1,2,3,4]
add = reduce(lambda a,b: a+b,numbers)
print(add)


#converting str into int usnig map and replace function

raw_data = ["$800","$500","$89","$1000"]

print("\n")
print(raw_data)
print("\n")
for i in raw_data:
    print(type(i))

clean_data = list(map(lambda cle: int(cle.replace("$","")),raw_data))
print("\n")

print("clean data\n")
print(clean_data)
for i in clean_data:
    print(type(i))



#now practice time
# so the question is find the double of each num using map function
nums = [1,2,3,4,5,6]
print("before ")
print(nums)

result = list(map(lambda n: n*2,nums))
print("\n")

print("after ")
print(result)


# so the question is from a list print only the positive num  using filter funtion

numbers = [1,-2,3,-4,5,-6,-7,-8,9,0]
print("before ")
print(numbers)
print("\n")

result = list(filter(lambda n : n >=0,numbers))

print("after ")
print(result)


#now practice time
# so the question is find cube
cube = lambda num: num ** 3
print(cube(3))


#question convert all lower case words from a list into upper case

words = ["apple","banana","orange","MANGO"]
print("before")
print(words)

print("\n")
result = list(map(lambda word: word.upper(),words))
print("after")
print(result)


# find odd num from a list usnig filter function

nums = [1,2,3,4,5,6,7,8,9,10]

result = list(filter(lambda num: num % 2 != 0,nums))

print("only odd numbers")
print(result)

#find the max num from a list using reduce function 
from functools import reduce

numbers = [5,10,15,20]
result = reduce(lambda a,b: a if a>b else b,numbers)
print(result)


# sord this list according to their last index
words = ["appld","banana","orangc","MANGb"]
words.sort(key=lambda w: w[-1]) # this will sort according to last index character
print(words)



prices = ["$90","$20","$50","$70"]

result = list(map(lambda p: int(p.replace("$","")),prices))

greater_than_50 = list(filter(lambda price: price >= 50 ,result))
print(greater_than_50)

'''