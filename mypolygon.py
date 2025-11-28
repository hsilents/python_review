import turtle
import math
bob = turtle.Turtle()
print(bob)
# bob.fd(100)
# bob.lt(90)
# bob.fd(100)
# bob.lt(90)
# bob.fd(100)
# bob.lt(90)
# bob.fd(100)

# def pologon(t,length,n,i):
#     for i in range(i):
#         t.fd(length)
#         t.lt(n)
    

def polygon(t, n, length):
    angle = 360 / n
    for i in range(n):
        t.fd(length)
        t.lt(angle)

# pologon(bob,200,60,6)



def circle(t, r):
    circumference = 2 * math.pi * r
    n = int(circumference / 3) + 1
    length = circumference / n
    polygon(t, n, length)

circle(bob,100)

turtle.mainloop()
