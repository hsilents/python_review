d = {"name":"pig","age":20}

d.items()

for k,v in d.items():
    print(k)
    print(v)

cheeses = ['Cheddar', 'Edam', 'Gouda']
numbers = [42, 123]
empty = []
print(cheeses, numbers, empty)


# text = '123fidu81u3'
# print(text.count('1'))


# def countdown(n):
#     while n>0:
#         print(n)
#         n = n-1
#     print ('blastoff!')
        

# countdown(8)


# 练习1

# import turtle
# bob = turtle.Turtle()

# def draw(t, length, n):
#     if n == 0:
#       return
#     angle = 50
#     t.fd(length*n)
#     t.lt(angle)
#     draw(t, length, n-1)
#     t.rt(2*angle)
#     draw(t, length, n-1)
#     t.lt(angle)
#     t.bk(length*n)

# draw(bob,20,5)

# turtle.mainloop()

#练习2

# def check_fermat():

#     a = int(input ('a'))
#     b = int(input ('b'))
#     c = int(input ('c'))
#     n = int(input ('n'))

#     if n>2:
#         fm = (a**n + b**n) / c**n
#         print(fm)

#     else :
#         print('n<2')


# check_fermat()


# 练习1

# import time

# x = time.time() 

# d = x //(60*60*24)
# h = (x - (d*60*60*24)) // (60*60)
# m = x - (d*60*60*24) - (h*60*60)

# print ('\n',d,'\n',h,'\n',m)


