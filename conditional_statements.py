# num=int(input())
# if num%2==0:       #elif is same as (elseif  in  java)
#     print('even')
# elif num==1:
#     print('one')
# elif num==2:
#     print('two')
# else:
#     print('incorrect ')


num=int(input())              # match is like (Switch in java)
match num:
    case 1:
        print('one')
    case 2:
        print('two')
    case _:
        print('incorrect')



