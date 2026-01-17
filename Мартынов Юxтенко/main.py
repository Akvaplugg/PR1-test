def add(a, b):
    return a + b

def is_even(number):
    return number % 2 == 0

def find_max(numbers):
    if not numbers:  # если список пустой
        return None
    return max(numbers)

def greet(name):
    return f"Привет, {name}!"

def square(x):
    return x * x

def factorial(n):
    if n < 0:
        raise ValueError()
    if n == 0:
        return 1
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def count_vowels(text):
    vowels = "аеёиоуыэюяaeiou"
    count = 0
    for char in text.lower():
        if char in vowels:
            count += 1
    return count

def convert_rub_to_usd(rubles, rate=0.011):
    if rubles < 0:
        raise ValueError()
    return round(rubles * rate, 2)  

