# class Calculator:

#     def __init__(self):

#         self.x=10

#     def add(self):
#         a=10
#         b=20
#         c=a+b
#         print(c)

# c1=Calculator()

# print(c1.x)

# c1.add()

# 2. No parameter, with return value

# class Calculator:

#     def __init__(self):

#         self.x=10

#     def add(self):
#         a=10
#         b=20
#         c=a+b
#         return c

# c1= Calculator()

# print(c1.x)

# r1=c1.add()
# print(r1)

# 3. With Parameter, No return value

# class Calculator:

#     def __init__(self):
#         self.x=10

#     def add(self, a, b):
#         c=a+b
#         print(c)

# c1=Calculator()

# print(c1.x)

# # c1.add(10, 20)
# # print(c1)

# n1=20
# n2=40
# c1.add(n1, n2)
# print(c1)

# 4. With Parameter, With return Value

# class Calculator:

#     def __init__(self):
#         self.x=20

#     def add(self, a, b):
#         c=a+b
#         return c

# c1=Calculator()

# print(c1.x)

# # r2=c1.add(30, 20)
# # print(r2)

# n1=30
# n2=20
# r2= c1.add(n1, n2)
# print(r2)

# class Fan:

#     def __init__(self):

#         self.brand="Bajaa"
#         self.color="Black"
#         self.cost=1500
#         self.NoOfBlades= 3
#         print(self)

# f1=Fan()

# print(f1)

# f2=f1
# print(f2)

# print(id(f1))
# print(id(f2))

#Declare a method and access the instance variable

# class Demo:

#     def __init__(self):
#         self.a=10
#         self.b=20

#     def disp(self):
#         x=100
#         print(x)
#         self.c=30
#         print(self.c)

# d1= Demo()

# print(d1.a)
# print(d1.b)

# d1.disp()

# print(d1.c)

# d1.z=40
# print(d1.z)

#Standard way of writing a class

# class Student:
#     def __init__(self, name, age, email, place):
#         self.name= name
#         self.age= age
#         self.email= email
#         self.place= place

# s1= Student("Rama", 22, "rama@gmail.com", "Banlgore")
# s2= Student("abc", 14, "abc@gmail.com", "Hassan")
# s3= Student("def", 15, "def@gmail.com", "Shivmogga")
# s4= Student("ghi", 18, "ghi@gmail.com", "Mysore")
# s5= Student("jkl", 21, "jkl@gmail.com", "Udupi")

# print(s1.name)
# print(s2.name)
# print(s3.name)
# print(s4.name)
# print(s5.name)
# print(s1)

#Static variable

# class Demo:
#     x=10

#     def __init__(self):
#         self.a=20

#     def disp(self):
#         print(self.a)
#         print(Demo.x)

# d1= Demo()
# print(d1.a)
# print(Demo.x)

# Demo.x=30
# print(Demo.x)

# d1.disp()

# Usage of static variable:

class Loan:
    r=2.5

    def __init__(self, p, t):
        self.p=p
        self.t=t

    def SI(self):
        s=((self.p*self.t*Loan.r)/100)

p1=Loan(100000, 2)
p1.SI()

p2=Loan(200000, 3)
p2.SI()

