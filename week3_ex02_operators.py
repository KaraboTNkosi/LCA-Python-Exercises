#Question 1: Arithmetic and Assignment Operators
x = 10
x += 3 
y = 5
y *= 2 
result = x/y
print(result)

#Question 2: Comparison and Logical Operators
a  = 3
b = 6
c = 2
condition1 = a > b 
condition2 = b % 2 == 0
final_condition = condition1 or (condition2 and (c <= a))
print(final_condition)

#Question 3: Conditional Statements 
#user input 
score = int(input("Enter your test score (0-100):"))
#grading system 
if 90 <= score <= 100:
  grade = "A"
elif 80 <= score <= 89:
  grade = "B"
elif 70 <= score <= 79:
  grade = "C"
elif 60 <= score <= 69:
  grade = "D"
else: 
  grade = "F"

print("Your grade is: " + grade)

#Question 4: Combining Operators and Conditionals 
#User Input 
num1 = float(input("Enter first number: "))
num2 = float(input("Enter a second number: "))
operation = input("Enter desired operation (+, -, *, /): ")

#Performing Operation
if operation == "+":
  result = num1 + num2 
elif operation == "-":
  result = num1 - num2
elif operation == "*":
  result = num1 * num2
elif operation == "/":
  if num2 == 0:
    result = "Error! Attempt to divide by zero"
  else:
    result = num1/num2
else:
  result = "Enter valid operation"

print("Operation result: " + str(result))