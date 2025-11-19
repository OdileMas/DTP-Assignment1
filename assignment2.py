#Question 1: 
#ask user to input integr,float and string

s =input("enter a string: ")
i = input("enter integer: ")
f = input("enter float: ")

#converting i and f in their correct type

it=int(i)
ft=float(f)

# printing types accordingly
print(type(s))
print(type(it))
print(type(ft))
#converting all in string in the list
all_of_them=[str(s),str(it),str(ft)]
print("the list of all as string: " , all_of_them)

#Question2:fixed codes and explainations
x="25"
y=5
print(int(x)*y) # this will give us 125
# correction the first beacause it have string and integer it would repeat 25 , 5 times so we changed 
#string to integer to have integer answer

#Question 3: 

celsius = float(input("Enter temperature in Celsius: "))  #it convert celicius in float number
kelvin = celsius + 273.15
fahrenheit = (celsius * 9/5) + 32
# printing their data types
print("Kelvin:", kelvin, "type:", type(kelvin))
print("Fahrenheit:", fahrenheit, "type:", type(fahrenheit))

#Question 4: 
a = 10
b = 20
#  using multiple assignment to swap
a, b = b, a
print("a =", a, "b =", b)  

#Question 5 :
#create 3 variable using one line code
a, b, c = 1, 2, 3
print("Before update:", a, b, c)

# update them using multiple assignment
a, b, c = 10, 20, 30
print("After update:", a, b, c)

#Question 6:

data = ["Python", 3.12, True, 500]
lang, version, flag, number = data
print(lang, version, flag, number)

#Question 7:

age_input = input("Enter your age: ").strip()
if age_input.isdigit():
    age = int(age_input)
    print("Your age is", age)
else:
    print("Invalid input. Please enter a numeric age.")

#Question 8: converting  a string list into integer

nums = ["1", "2", "10", "25"]
nums_int = [int(x) for x in nums]
print(nums_int) 

#Question 9: 

items = [True, 55, 3.14, "hello"]
items_str = [str(x) for x in items]
print(items_str)  # it will give the output looking like this ['True', '55', '3.14', 'hello']

#Question 10: 

values = []
for i in range(5):
    v = input(f"Enter value {i+1}: ")
    values.append(v)

print("First:", values[0])
print("Last:", values[-1])
print("Full list:", values)

#Question 11:

nums = list(range(1, 51))
evens = [n for n in nums if n % 2 == 0]
print(evens)

#Question 12:

import random
rand_list = [random.randint(1, 100) for _ in range(10)]
print(rand_list)

#Question 13:

fruits = ["apple", "banana", "mango"]
fruits.append("orange")         # add orange at end
fruits.insert(1, "kiwi")        # insert kiwi at index 1
# replace banana with grapes
for idx, val in enumerate(fruits):
    if val == "banana":
        fruits[idx] = "grapes"
# remove mango (if present)
if "mango" in fruits:
    fruits.remove("mango")
print(fruits)

#Question 14:

data = [1, 2, 2, 3, 4, 3, 5, 1]
unique = []
for x in data:
    if x not in unique:
        unique.append(x)
print(unique)

#Question 15:

names = ["alice", "Bob", "charlie"]
upper_names = [n.upper() for n in names]
print(upper_names)

#Queation 16:

words = ["python", "Java", "ruby", "C++", "Go"]
# case-insensitive sort
words_sorted = sorted(words, key=lambda s: s.lower())
# reverse the sorted list
words_sorted.reverse()
print(words_sorted)

#Question 17:

users = [{"name": "A", "age": 30}, {"name": "B", "age": 22}, {"name": "C", "age": 27}]
users_sorted = sorted(users, key=lambda u: u["age"])
print(users_sorted)

#Question 18:
nums = [10, 4, 2, 50, 3]
nums_desc = sorted(nums, reverse=True)  # reverse=True avoids calling .reverse()
print(nums_desc)

#Question 19:
nums = list(range(1, 21))
first5 = nums[:5]
last5 = nums[-5:]
# even-position numbers: depends if "position" means index starting 0 or 1.
# Common interpretation: even positions (2,4,6...) using 1-based indexing -> indices 1,3,5 -> slice start at 1 step 2
even_positions_1based = nums[1::2]  # elements at positions 2,4,...
reversed_list = nums[::-1]

print("first5:", first5)
print("last5:", last5)
print("even-position (1-based):", even_positions_1based)
print("reversed:", reversed_list)

#Question 20: 
data = [100, 200, 300, 400, 500]
# middle items (excluding first and last) are indices 1..-2
middle = data[1:-1]
print(middle)  # [200, 300, 400]

#Question 21: 
letters = ["P", "y", "t", "h", "o", "n"]
word = "".join(letters[:])  # join the whole list
print(word)  # Python

# Example of joining a slice (first 3 letters)
print("".join(letters[:3]))  # Pyt

# Question 22:
nums = list(range(1, 31))
multiples_of_3 = [n for n in nums if n % 3 == 0]
multiples_of_5 = [n for n in nums if n % 5 == 0]
div_by_both = [n for n in nums if n % 3 == 0 and n % 5 == 0]  # which is multiples of 15

print("3s:", multiples_of_3)
print("5s:", multiples_of_5)
print("both:", div_by_both)

#Question 23:
sentence = input("Enter a sentence: ").strip()
words = sentence.split()
first_three = words[:3]
last_two = words[-2:]
reversed_words = words[::-1]

print("First 3 words:", first_three)
print("Last 2 words:", last_two)
print("Reversed words:", reversed_words)

#Question 24:
s = "John,25,Engineer;Mary,30,Doctor;Sam,22,Designer"
people = [part.split(",") for part in s.split(";")]
print(people)
# Result: [['John', '25', 'Engineer'], ['Mary', '30', 'Doctor'], ['Sam', '22', 'Designer']]

#Question 25:
lst = []
for n in range(1, 21):
    lst.append(n)

# remove odd numbers (create new list of evens)
lst = [x for x in lst if x % 2 == 0]

# sort descending
lst_sorted_desc = sorted(lst, reverse=True)

# slice top 3
top3 = lst_sorted_desc[:3]

print("After removing odds:", lst)
print("Sorted desc:", lst_sorted_desc)
print("Top 3:", top3)








