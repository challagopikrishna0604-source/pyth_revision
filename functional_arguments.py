# default  functional argument 

# def add(num1=0,num2=0):
#     return num1+num2
# result=add(4)
# print(result)


# variable length argument
# def add(num1,*num2):
#     print(num1)
#     print(num2)
#     return 0
# result=add(4,5,6,7)
# print(result)


# keyword arguments

# def person(name,**kwlargs):
#     print("name :",name)
#     for k,v in kwlargs.items():
#         print(k," : ",v)

# person(name='navin',age=30,loc='pune',tech='python')


def person(name,**age):
    print("name :",name)
    print("age :",age)
person(name='navin',age=30,loc='pune',tech='python')