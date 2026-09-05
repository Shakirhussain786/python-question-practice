#args and kwargs learning
'''

def add(*args):
    sum = 0

    for arg in args:
        sum +=   arg

    return sum

print(add(1,2))



# kwargs

def info(name,age,skill):
    print("name = ",name)
    print("age = ",age)
    print("skill = ",skill)

info(skill=55,name="shakir",age=22)



def info(**kwargs):
    print("\nthis is values....\n")
    for val in kwargs.values():
        print(val)

    print("\nthis is keys....\n")
    for key in kwargs.keys():
        print(key)
info(skill="coder",name="shakir",age=22,city="pakistan")


def info(name="muhammad",age=20,skill="coder"): # defoult parameter
    print("name = ",name)
    print("age = ",age)
    print("skill = ",skill)

info() # if we not give any argument is our function so the defoult parameter will add or print




def demo(a,b=10,*args,**kwargs):

    print("a = ",a)
    print("b = ",b)
    print("args = ",args) # args type tuple
    print("kwargs = ",kwargs) # kwargs type dictionary

# tips use single star "*" is must and the args name is optional 
# tips use double star "**" is must for kwargs and the kwargs name is optional: 
# (kwargs and args is just a varibale name but use star "*" is must)


demo(1,2,3,4,5,6,7,8,2, x=12,y=13)



def add(*args):
    total = 0 
    for i in args:
        total += i

    return total

nums = [1,2,3,3,4,4,5,5,5,5,5,54,4444,444,5556,7777,88,22]
print("sum = ",add(*nums))


def add(**kwargs):

    print("\nthis is values....\n")
    for val in kwargs.values():
        print(val)

    print("\nthis is keys....\n")
    for key in kwargs.keys():
        print(key)

nums = {"a":22,"b":34,"c":55}
add(**nums)


# now practice time

def total(*args):
    sum = 0
    for arg in args:
        sum += arg
    return sum

print(total(33,33,333,1))



def product(*args):
   
    for i in range(len(args) - 1):
        for arg in args:
            p = 1 * arg
            p += arg


    return p

print(product(1,2,3,4)) #



def how_many(*args): # cheacking how many arrgument are given by the user
    count = 0

    for arg in args:
        count += 1
    return "total argument passed :",count

print(how_many(11,22,3,4,5,6,2,44,5,6,6,6,6,6,6,6,6,6))



#kwargs

def describe(**kwargs):
    for item in kwargs.items():
        print(item)

describe(name="shakir",age=18)



def highest_value(*args): # print the max num is our args without using max function

    max_num = 0

    for arg in args:
        if arg > max_num:
            max_num = arg
        else:
            continue
    return max_num

print(highest_value(1,3,33,44,55,66,1,99))


def highest_value(*args): # print the max num using max function

    return max(args)

print(highest_value(1,3,33,44,55,66,1,99))



def add_using_list(a,b,c):

    return a + b + c

nums = [33,63,4]
print(add_using_list(*nums))



def add_using_list(*args):

    return sum(args)

nums = [33,63,4,3,45,66,778,994,322,22]
print(add_using_list(*nums))


def order(customer,*item,**details):

    return "name : ",customer , "item : ",item ,"details",details

print(order("coder","pizza",discount=100))



# interveiw question

def f(a , b=2 ,*args , **kwargs):
    print(a , b , args , kwargs)

f(1) # try to predict output: 


out put should like this 
#output
12(){}

def f(a , b=2 ,*args , **kwargs):
    print(a , b , args , kwargs)

#f(1,2,3,4,x=5) # output: 1 2 (3,4) {'x':5} # i guess write 

#f(1,x=9) # output: 1 2 () {'x':9} # i guess write 


# question 5
def my_sum(*args,sep=" + "):

    saperate = ""
    total = 0
    for arg in args:
        saperate = saperate + str(sep , arg , sep)
        total += arg 

    return saperate,"=",total

    

print(my_sum(1,2,3,4,5,6))

'''

