#Question 1: Basic Function Definition and Calling
#defining function
def greet():
  print("Hello, World!")

#Calling function
greet()

#Question 2: Function with Parameters

#defining function
def personalized_greeting(name):
  print("Welcome " + name)

#calling function
personalized_greeting("Karabo")

#Question 3: Function with Return Value

#defining the function
def square(num):
  return num * num 

#calling the function with the number 5 + printing the result
print("The square of the number is " + str(square(5)))

#Question 4: Function with Multiple Parameters and Return Value 

#defining function
def rectangle_area(length, width):
  return length * width

#calling the function and printing the results 
print("The area of the rectangle is ", str(rectangle_area(4, 5)))

#Question 5: Using a Function as an Argument

#defining the function
def apply_operation(function, num):
  return function(num)

def double(num):
  return num * 2

#Using "double" in "apply_operation"
result1 = apply_operation(double, 7)

print(result1)

#Using 'apply_operation' with 'square'
result2 = apply_operation(square, 3)

print(result2)
