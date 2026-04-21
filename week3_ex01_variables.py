#Question 1: Variable Assignment and String Manipulation
username = input("What is your name?") 
#input function allows users to input data
age = input("How old are you?")
#Greeting
print("Hello " + username + " you are " + age + " years old." )

#Question 2: Integer Operations
rectanglelength = int(input("Enter the length of a rectangle?"))
rectanglewidth = int(input("What is the width of the triangle?"))
#Calculating the area of the triangle
triarea = rectanglelength * rectanglewidth
print("The area of the rectangle is " + str(triarea))

#Working Floats 
celisiustemp = float(input("Enter the temperature in Celsius:"))
print("The temperature is " + str(celisiustemp) + " degrees celsius")

#Coverting to Farenheit
farentemp = (celisiustemp * 9/5) + 32
print(str(round(farentemp, 2)) + " Farenheit")