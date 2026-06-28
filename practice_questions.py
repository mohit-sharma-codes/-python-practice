# Q1 - Multiply two numbers
def multiply(a, b):
    return a * b

print(multiply(4, 5))  # 20

# Q2 - Check Even or Odd
def is_even(number):
    if number % 2 == 0:
        message = "Even"
    else:
        message = "Odd"
    return message

print(is_even(4))  # Even
print(is_even(7))  # Odd

# Q3 - Last 3 elements using slicing
nums = [10, 20, 30, 40, 50]
print(nums[2:])  # [30, 40, 50]

# Q4 - Greet function
def greet(naam):
    message = "Hello, " + naam + "!"
    return message

print(greet("Mohit"))  # Hello, Mohit!

# Q5 - Max of three numbers
def max_of_three(a, b, c):
    if a > b and a > c:
        return a
    elif b > a and b > c:
        return b
    else:
        return c

print(max_of_three(3, 9, 5))  # 9

# Q6 - List operations
fruits = ["mango", "banana", "apple"]
fruits.append("cherry")
fruits.remove("banana")
print(fruits)  # ['mango', 'apple', 'cherry']

# Q7 - Calculate Grade
def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "Fail"

print(calculate_grade(85))  # B

# Q8 - Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

print(celsius_to_fahrenheit(0))    # 32.0
print(celsius_to_fahrenheit(100))  # 212.0

# Q9 - Find largest without built-in
numbers = [5, 3, 8, 1, 9, 2]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print(largest)  # 9

# Q10 - FizzBuzz
def fizzbuzz(n):
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    elif n % 3 == 0:
        return "Fizz"
    elif n % 5 == 0:
        return "Buzz"
    else:
        return n

print(fizzbuzz(15))  # FizzBuzz
print(fizzbuzz(3))   # Fizz
print(fizzbuzz(5))   # Buzz
print(fizzbuzz(7))   # 7
