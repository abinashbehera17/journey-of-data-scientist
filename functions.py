#Functions/ Methods

# it has a name
# while defining any function, it always starts with the keyword 'def'
# it helps you perform specific work or function

# Write a function is_even(num) → returns True if number is even.
# def is_even(number):
#     # print("Your number:", number)
#     return number % 2 == 0   


# num = int(input("Enter your number: "))   
# print(is_even(num))  



# Write a function average(a, b, c) → returns average of 3 numbers.
# def average(a,b,c):
#     print("Your number:", a , b,c)
#     return (a+b+c)/3


# num1 = int(input("Enter your number: "))
# num2 = int(input("Enter your number: "))   
# num3 = int(input("Enter your number: "))   

# # average(num1,num2,num3)

# print(average(num1,num2,num3))  


# Write a function reverse_string(s) → returns reversed string.
def reverse_string(s):
    reversed_s = ""  
    for char in s:   
        reversed_s = char + reversed_s  
    return reversed_s


text = "hello"
print(reverse_string(text))   

# def reverse_string(s):
#     return s[::-1]


# print(reverse_string("heluo"))   


# Write a function count_vowels(s) → counts vowels in a string.

# def count_vowels(S):
#     vowels="aeiouAEIOU"
#     count=0
#     for char in S:
#         if char in vowels:
#             count += 1
#     return count

# text = count_vowels("Eduvateskills")
# print("Totals vowels in word:",text)




    
# Write a function max_of_list(numbers) → finds maximum in a list.
# def max_of_list(num):
#     return max(num)

# nums=[2,90,33,45]
# print (max_of_list(nums))




# Write functions:

# add_student(students, name, marks) → add student (dict inside list).

# find_topper(students) → return name of highest scorer.

# average_marks(students) → return average marks.

# Test with 3 students.



