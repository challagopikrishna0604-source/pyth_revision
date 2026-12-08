from functools import reduce 



#higher order function

# def square(num):
#     return num*num
# def cube(num):
#     return num*num*num
# def operate(value,operation):
#     return operation(value)

# value=5
# result=operate(value,cube)
# print(result)


#Anonymous function
# add=lambda a,b:a+b
# print(add(4,5))


#Filter function

# nums=[4,2,9,7,5,1,6,8]
# evens=list(filter(lambda n:n%2==0,nums))
# print(evens)


# map function
# doubles=list(map(lambda n:n*2,evens))
# print(doubles)

# reduce functions
# sum=reduce(lambda a,b:a+b,doubles)
# print(sum)


# Decorators
def reuse(func):
    def wrap(a,b):
        if a<b:
            a,b=b,a
        return func(a,b)

    return wrap
        
@reuse
def divide(a,b):
    return a/b
@reuse
def add(a,b):
    return a+b

div=divide(2,3)
print(div)

addition=add(3,4)
print(addition)
