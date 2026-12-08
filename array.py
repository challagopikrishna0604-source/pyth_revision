from array import *

# arr1=array('i',[33,4,55,5,66])  # 'i'  means integer array
# print(arr1.buffer_info())
# for n in arr1:
#     print(arr1.tolist())

# arr1=array('i',[33,4,55,5,66])
# arr2=arr1

# arr1[2]=54
# print(arr1)
# print(arr2)


# arr1=array('i',[33,4,55,5,66])
# arr2=array('i',arr1.tolist())

# arr1[2]=54
# print(arr1)
# print(arr2)


arr1=array('i',[33,4,55,5,66])
arr2=array(arr1.typecode,(n for n in arr1))

arr1[2]=54

print(arr1)
print(arr2)



