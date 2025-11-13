# Question 1 : it will Prints "Hello, World!" on the screen
print("Hello, World!")

# Question 2 : Asks for your name and prints a  greeting with your name and welcoming message
name = input("Enter your name: ")
print("Hello, " + name + "! Welcome to Python.")

# Question 3 : Demonstrates variables with integers, strings, and floats
age = 23        # integer
name = "Odile"  # string
height = 1.65   # float

print(age, name, height)# it will print tht 23 odile 1.65 as output

# Question 4 : Expressions vs. Statements
x = 10          # statement 
y = 5 + 2       # expression (5 + 2 is equal to 7)
print(x, y) # it will give output 10 7

#Question 5 : 
print(5 + 3) # it will give 8
print("Python".upper()) # it will make python in upper case like PYTHON 
print(len("Hello")) # it will give the length of word hello which is 5

#Question 6 : Converts Celsius to Fahrenheit
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = (celsius * 9/5) + 32
print("Temperature in Fahrenheit:", fahrenheit) # it will give fahrenheit according to celicious you inputed in

#Question 7 : Sentence operations
sentence = input("Enter a sentence: ")
print("Total characters:", len(sentence)) # it will give length of the sentence you give
print("Uppercase:", sentence.upper()) # it will print it in upper case
print("Contains 'Python'?", "Python" in sentence) # it will give false if there is no python in the sentence otherwise it is true

# Question 8 : Boolean logic for going outside
is_raining = True
have_umbrella = False

if is_raining and not have_umbrella:
    print("Stay inside.") # it will print stay inside because it is raining and you have no umbrella
elif is_raining and have_umbrella:
    print("You can go outside, take your umbrella.") # this will not appear because the condition will not be meeted
else:
    print("Enjoy your day outside!") # this also will not appear

# Question 9 : Calculate and print age next year
age = int(input("Enter your current age: ")) # you will input your age
next_year_age = age + 1
print("Next year, you will be", next_year_age, "years old.") # it will print your next yeaar age means adding one year to the year you inputed

# Question 10 : Compare two numbers
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if num1 > num2:
    print(num1, "is greater than", num2)
elif num2 > num1:
    print(num2, "is greater than", num1)
else:
    print("Both numbers are equal.")
# it will compare the numbers you entered and tell you what is greater than other

#Question 11 :  Even or Odd
number = int(input("Enter a number: "))
if number % 2 == 0:
    print("The number is even.")
else:
    print("The number is odd.")
    # it will tell you if the number you entered is even or odd

#Question 12 : Age group classification
age = int(input("Enter your age: "))

if age < 13:
    print("You are a child.")
elif age <= 19:
    print("You are a teenager.")
else:
    print("You are an adult.")

    # it will tell you where you belong according to the age you entered


# Question 13 : Grade evaluation
score = int(input("Enter your score: "))

if 80 <= score <= 100:
    print("Excellent")
elif 60 <= score < 80:
    print("Good")
else:
    print("Needs Improvement")
    # it will tell you excellent if it is 80 and above , if it is from 60 to 79 it 
    # will tell you good else it will tell you that you need improvement

# Question 14 : Login simulation
username = "admin"
password = "12345"

user_input = input("Enter username: ")
pass_input = input("Enter password: ")

if user_input == username and pass_input == password:
    print("Login successful!")
else:
    print("Access denied.")
# it will give login successful if the usename and password are same as
#  what is initialized else it will give access denied message

# Question 15 : List of fruits

fruits = ["apple", "banana", "mango", "orange", "grape"]
fruits.append("watermelon")     # Add a fruit called watermelon
fruits.remove("banana")   # Remove a fruit called banana
print("Updated list:", fruits) # it will print the updated list of fruits

# Question 16 : Tuple for student info

student = (222009783, "Odile", "Computer Engineering")
print(f"Student ID: {student[0]}, Name: {student[1]}, Course: {student[2]}")
# it will print the student info

# Question 17 : Dictionary of students and grades
grades = {"John": 45, "Mary": 78, "Alex": 56, "Lucy": 89}
print("Students who scored above 50:")
for name, score in grades.items():
    if score > 50:
        print(name) # it will show names of those who scored above 50

# Question 18 : Update and delete in dictionary
grades = {"John": 45, "Mary": 78, "Alex": 56, "Lucy": 89}
grades["Mary"] = 82      # Update Mary's grade
del grades["John"]       # Delete John's record
print("Updated dictionary:", grades)# it will print the updated grades dictionary

# Question 19 : Set operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference:", set1 - set2)

# Question 20 : For loop from 1 to 10
for i in range(1, 11):
    print(i)

#Question 21 :  While loop asking until user enters 0
number = int(input("Enter a number (0 to stop): "))
while number != 0:
    number = int(input("Enter a number (0 to stop): "))
print("Loop ended.")

#Question 22 : List comprehension for even numbers 1–30
evens = [n for n in range(1, 31) if n % 2 == 0]
print(evens)

# Question 23 : Loop through dictionary of names and ages
people = {"John": 25, "Mary": 30, "Alex": 22}
for name, age in people.items():
    print(f"{name} is {age} years old.")

# Question 24 : Multiplication table 1 to 5
for i in range(1, 6):
    for j in range(1, 6):
        print(i * j, end="\t")
    print()
