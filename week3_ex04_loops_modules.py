#Question 1: Using a for loop with a list
#making list of fruits 
fruits = ["strawberries", "cherries", "apples", "grapes", "bananas"] 

# for loop
i = 0
for i in fruits:
  print(i);

#Question 2: Using a while loop for a countdown
count = 5;
while count > 0:
  print(count)
  count -= 1 #count = count-1

#Question 3: Using a for loop with range()
for num in range(1, 11):
  print(num * num); #num ** 2

#Question 4: Using the random module

#Importing the module 
import random 

#Creating a list of colours
colours = ["pink", "orange", "blue", "yellow", "lilac"]

#for loop selecting and printing 3 random colours from the list 
for a in range(3): #specifying how many colours 
  random_colours = random.choice(colours) #choice - chooses from a non-empty sequence 
  print(random_colours);

#Question 5: Creating and using a custom module

#Import the math_operations.py module
import math_operations

#Create a simple calculator 
while True: #Creating infinite loop 
  operation_choice = input("Select an operation from the following: (+, -, *, /)")
  num1 = float(input("Enter first number: ")); num2 = float(input("Enter second number: "))
  if operation_choice == "+":
    print(math_operations.add(num1, num2))
  elif operation_choice == "-":
    print(math_operations.subtract(num1, num2))
  elif operation_choice == "*":
    print(math_operations.multiply(num1, num2))
  elif operation_choice == "/":
    print(math_operations.divide(num1, num2))
  else: 
    print("Invalid option. Please try again.")
