#Question 1: Creating and Modifying Lists 
#Creating List of Fruits 
fruits = ["kiwi", "grapefruit", "apples", "oranges"]

# Adding fruit to the end of the list 
fruits.append("dragonfruit")

#Insert a fruit at the beginning of the list
fruits.insert(0, "strawberry")

#Removing a fruit from the list
fruits.remove("grapefruit")

print(fruits)

#Question 2: List Operations
# Creating list of numbers 
numbers = [1, 2, 3, 4, 5]

print("Original numbers: " + str(numbers));

#Creating list numbers squared 
numbers_squared = []
for num in numbers: #pulling numbers so I can work with them 
  numbers_squared.append(num * num)

print("Squared Numbers: " + str(numbers_squared));

#Find the sum and average of the numbers 
total = sum(numbers)
average = total/len(numbers) #len() - returns the number of items in the list/container 

#Print results
print("Sum of Original Numbers: " + str(total));
print("Average of Original Nuber: " + str(average));

#Question 3: Creating and Modifying Dictionaries 
countries = {
  "China": "Hong Kong",
  "Cuba": "Havana",
  "Egypt": "Cairo",
  "France": "Paris"
}

#Adding a new country-capital pair
countries["Germany"] = "Berlin"

#Updating the capital of an existing country
countries["China"] = "Beijing"

#Removing a country-capital pair
countries.pop("Cuba")

#Printing the modified list
print(countries)

#Question 4: Dictionary Operations 
fruit_colours = {
  "Strawberry": "Red",
  "Banana": "Yellow",
  "Kiwi": "Brown",
  "Watermelon": "Green"
}

#Print all the fruits 
print("Fruits: ", fruit_colours.keys())

#Print all the colours
print("Colours: ", fruit_colours.values())

#Print each fruit and its colour 
for fruit, colour in fruit_colours.items():
  print(fruit, ": ", colour)

#Check if a fruit is in the dictionary + print its colour
if "Kiwi" in fruit_colours: 
  print(fruit_colours["Kiwi"])
else:
  print("Fruit not found")
