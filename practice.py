# Sales data for a particular product
quantity_sold = 500
price_per_unit = 9.99
cost_per_unit = 7.50

# Calculate the total revenue
total_revenue = quantity_sold * price_per_unit
print("Total revenue: $", total_revenue)


coin_milestones = [100, 500, 1000]
messages = ["Wow! You earned 100 coins!",  "Excellent! You've reached 500 coins!", "Fantastic! You're a coin master!"]

for milestone in coin_milestones:
  current_message = messages[coin_milestones.index(milestone)]
  
  # Print the congratulatory message
  print(current_message)

  for num in range (1,11):
    if num % 2 == 0:
        print(num)

numbers = [5, 10, 15, 20, 25]
total = 0
for num in numbers:
    total += num

print(f"The sum is:{total}")



user_input = input("Enter a string: ")
new_string = ""

for char in user_input:
    if char.lower() in "aeiou":
        new_string += "*"
    else:
        new_string += char

print(new_string)

num = int(input("Enter a positive number: "))

while num >= 0:
    num = int(input("Enter a positive number: "))

print("Goodbye!")

numbers = [1,2,3,4,5,6,7,8,9,10]

for num in numbers:
    if num > 5:
        print(num)


# Create a list of numbers from 1 to 10
numbers = list(range(1, 11))

# Loop through the list and print numbers greater than 5
for num in numbers:
    if num > 5:
        print(num)

#reversing a list
#1.slicing
numbers = [1,2,3,4,5]
reversed_numbers = numbers[::-1]
print(reversed_numbers)

# [::-1] means start at the end, move backwards
#2.using reverse()
numbers = [1,2,3,4,5]
numbers.reverse()
print(numbers)

#3. reversed()function
numbers = [1,2,3,4,5]
rev = reversed(numbers)
print(list(rev))
#reversed() returns an iterator, so you must convert it to a list


#dictionaries
person = {'name': 'Emma', 'age': 28}

# Add new key-value pair
person['country'] = 'USA'

print(person)

#removing a key value pair
person = {'name': 'Alice', 'age': 25, 'city': 'London'}

# Remove the key 'age'
del person['age']   # Option 1
# OR: person.pop('age')  # Option 2

print(person)

# Write a program to create a dictionary named my_dict containing 
# {'a': 1, 'b': 2, 'c': 3} and use a loop and the items() method to 
# print all keys and their corresponding values.

# Create the dictionary
my_dict = {'a': 1, 'b': 2, 'c': 3}

# Loop through the dictionary using items() to get key and value
for key, value in my_dict.items():
    print(f"Key: {key}, Value: {value}")




