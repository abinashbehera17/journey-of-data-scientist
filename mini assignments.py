# pallindrom 
n = int(input("Enter a number "))
a=n
r=0
while (n>0):
    d=n%10
    r=r*10+d
    n=n//10
if(a==r): 
 print("Your palindrom number is ", r)
else:
 print("Your number is not a palindrom ",r)




# # Armstrong
# n = int(input("Enter a number "))
# cubes=0
# num=n
# while(n>0):
#   digit=n%10
#   cubes+= digit**3
#   n=n//10
# if(num==cubes):
#  print("Armstrong number is ", cubes)
# else:
#   print("Not an armstrong number ")



# f=0
# f=[]
# n = int(input("Enter a number "))
# for i in range(1,n):
#     if(n%i == 0):
#         f.append(i)
# print("Factors are : ",f)





# n = int(input("enter a number "))

# a=0
# b=1

# print("Fibonacci series:")

# for i in range(n):
#     print(a, end=" ")
#     a,b=b,a+b

