import math
import random

print("--- Task 1: Store ---")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
total = price * quantity
if total > 1000:
    total -= (total * 0.10)
print(f"Total to pay: {total}")


print("\n--- Task 2: Prime Numbers ---")
number = int(input("Enter a natural number: "))
is_prime = True
for i in range(2, int(number**0.5) + 1):
    if number % i == 0:
        is_prime = False
        break
if is_prime and number > 1:
    print("The number is prime")
else:
    print("The number is not prime")


print("\n--- Task 3: Quadratic Equation ---")
a = float(input("Enter a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
discriminant = b**2 - 4*a*c

if discriminant > 0:
    x1 = (-b + math.sqrt(discriminant)) / (2*a)
    x2 = (-b - math.sqrt(discriminant)) / (2*a)
    print(f"x1 = {x1}, x2 = {x2}")
elif discriminant == 0:
    x = -b / (2*a)
    print(f"x = {x}")
else:
    print("No real roots")


print("\n--- Task 4: Temperature Converter ---")
direction = int(input("1 - to Fahrenheit, 2 - to Celsius: "))
temp = float(input("Enter temperature: "))
if direction == 1:
    result = temp * 9/5 + 32
    print(f"In Fahrenheit: {result}")
elif direction == 2:
    result = (temp - 32) * 5/9
    print(f"In Celsius: {result}")


print("\n--- Task 5: Triangle Area ---")
a = float(input("Enter side a: "))
b = float(input("Enter b: "))
c = float(input("Enter c: "))
if a + b > c and a + c > b and b + c > a:
    semi_perimeter = (a + b + c) / 2
    area = math.sqrt(semi_perimeter * (semi_perimeter - a) * (semi_perimeter - b) * (semi_perimeter - c))
    print(f"Triangle area: {area}")
else:
    print("Triangle does not exist")


print("\n--- Task 6: Leap Year ---")
year = int(input("Enter year: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Leap year")
else:
    print("Not a leap year")


print("\n--- Task 7: Sum of Digits ---")
num = int(input("Enter an integer: "))
num = abs(num)
sum_of_digits = 0
while num > 0:
    sum_of_digits += num % 10
    num //= 10
print(f"Sum of digits: {sum_of_digits}")


print("\n--- Task 8: Palindrome ---")
text = input("Enter a string: ")
cleaned_text = text.replace(" ", "").lower()
if cleaned_text == cleaned_text[::-1]:
    print("It is a palindrome")
else:
    print("It is not a palindrome")


print("\n--- Task 9: GCD (Greatest Common Divisor) ---")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
while a != 0 and b != 0:
    if a > b:
        a %= b
    else:
        b %= a
print(f"Greatest Common Divisor: {a + b}")


print("\n--- Task 10: Factorial ---")
n = int(input("Enter number n: "))
factorial = 1
for i in range(1, n + 1):
    factorial *= i
print(f"Factorial: {factorial}")


print("\n--- Task 11: Average ---")
random_numbers = [random.randint(1, 100) for _ in range(10)]
average = sum(random_numbers) / len(random_numbers)
print(f"List of numbers: {random_numbers}")
print(f"Average: {average}")


print("\n--- Task 12: Bubble Sort ---")
numbers = [int(input(f"Enter number {i+1}: ")) for i in range(5)]
n = len(numbers)
for i in range(n):
    for j in range(0, n - i - 1):
        if numbers[j] > numbers[j + 1]:
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
print(f"Sorted list: {numbers}")


print("\n--- Task 13: Remove Spaces ---")
string = input("Enter a string: ")
print(f"String without spaces: {string.replace(' ', '')}")


print("\n--- Task 14: Word Count ---")
sentence = input("Enter a sentence: ")
print(f"Word count: {len(sentence.split())}")


print("\n--- Task 15: Multiplication Table ---")
n = int(input("Enter number n: "))
for i in range(1, 11):
    print(f"{n} * {i} = {n * i}")