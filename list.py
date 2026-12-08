
# h=[45,87,21,24,99,99]

# h.apppend(33)
# h.extend([21])
# h.pop()
# h.remove(21)
# print(h[1:4])
# h.reverse()
# reverse=h[::-1]

# if 10 in h:        #for finding a value in the list
#     print('found')

# h=list(set(h))  # to remove duplicates in the list

# largest = lst[0]  #largest num in list

# for num in lst:
#     if num > largest:
#         largest = num

# print(largest)



import copy

a = [[1, 2], [3, 4]]

b = copy.copy(a)      # shallow
c = copy.deepcopy(a)  # deep

print(b)
print(c)