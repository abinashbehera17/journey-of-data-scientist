# Classes, Functions, Modules, Packages and Imports
# class <classname> :
# Properties and Functions
# What is the class concept and why? >> reusability

# class student:
#     name = "Manideep"
#     roll = 3
#     subject = "Data Science"

# s3 = student() #object initialized and defined
# s4 = student() #object = <classname>()
# print(s3.name)
# print(s4.name)
# print(student.name)

# init -> keyword for initialization of objects 
# automatically runs on creation of objects
# below is all about attributes in a class

# class student:
#     course = "Data Science" #class owned property

#     def __init__(self, name, roll): # object owned properties
#         self.name = name 
#         self.roll = roll

    


# s1 = student("Manideep", 34) # the brackets do not belong to the class, but to the init of the class
# print(s1.name)
# print(s1.roll)
# print(s1.course)

# s2 = student("Abinash", 45)
# s3 = student("Sucharu", 46)

# below is all about functions

class student:
    course = "Data Science" 
    address = "DLF" 
    roll = 89 #less priority compared object/ instance owned attributes
    classname = "EduvateSkills"   # class owned property/attributes which is default for all objects

    def __init__(self, n="Unkown", roll=0): # a function which allows objects to own properties/ attributes # the value passed here are called arguement or parameter
        self.n = n 
        self.roll = roll

    # enter, study, doubts, exit >> functions are specific actions that are performed
    def greet(self):
        print("Welcome to the", self.course, "class")

    @classmethod
    def clsbegin(cls):
        print("Your class has already begun for the", cls.roll)

    #func - user-input single integer to print "You entered the class at {time}"


student("Manideep", 34) # the brackets do not belong to the class, but to the init of the class
print(student.n)
print(student.roll)
# print(s1.course)
# print(s1.address)
# s1.greet()
# s1.clsbegin()

# s2 = student("Abinash", 45) #object/ instance 2 created of class student
# s3 = student()
# print(s3.n, s3.roll)
# s4 = student("Ipshita", 7)
# hre = student("Sneha", 99)
# hre.clsbegin()

# wap to create an animal class, define different animal as object which should have some similar functions ex, breathe, eat, poop
# wap to define a car company as class which should have attributes like model, color, wheels. these attributes should vary from object to object

# methods are commonly of 3 types
# classmethods - 1. methods should have a decorater - @classmethod, 2. cls is the arguement taken here, 3. checks in class attributes only
# instancemethods - 1. methods which take arguement as self, 2. gives priority to instance attribute first and then to class attributes
# staticmethods -1. neither take 'self' nor 'cls' for argument, 2. it gives priority to none, 3. can intialize without any argument ,
# special methods - dunder (Double UNDERscore) -(only init method defaultly exists even if the user has not created one)