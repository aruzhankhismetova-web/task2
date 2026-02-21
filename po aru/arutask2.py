#1

def sum_two_numbers(a, b):
    return a + b


a = 3
b = 7
print(f"{a} + {b} = {sum_two_numbers(a, b)}")


#2

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"


def check_even_odd_ternary(num):
    return "Even" if num % 2 == 0 else "Odd"

num = 4
print(f"{num} is {check_even_odd(num)}")

#3

def factorial_iterative(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)


n = 5
print(f"Factorial of {n} = {factorial_iterative(n)}")  


#4

def sum_of_list(nums):
    total = 0
    for num in nums:
        total += num
    return total


nums = [1, 2, 3, 4]
print(f"Sum of {nums} = {sum_of_list(nums)}") 

#5

def max_in_list(nums):
    if not nums:
        return None
    
    maximum = nums[0]
    for num in nums:
        if num > maximum:
            maximum = num
    return maximum


nums = [1, 9, 3, 4]
print(f"Maximum in {nums} = {max_in_list(nums)}") 


#6


text1 = "hello world"
vowels = "aeiouAEIOU"
count = 0

for char in text1:
    if char in vowels:
        count += 1

print(f"6. Text: '{text1}'")
print(f"   Number of vowels: {count}")



#7


text2 = "python"
reversed_text = ""


for i in range(len(text2) - 1, -1, -1):
    reversed_text += text2[i]

print(f"\n7. Original: '{text2}'")
print(f"   Reversed: '{reversed_text}'")


reversed_text2 = text2[::-1]
print(f"   Reversed (using slicing): '{reversed_text2}'")


#8

def is_palindrome(text):
    
    cleaned_text = ''.join(text.lower().split())
    
    
    return cleaned_text == cleaned_text[::-1]

text = "radar"
print(f"Text: '{text}'")
print(f"Is palindrome? {is_palindrome(text)}") 


#9

def fibonacci(n):
    if n < 0:
        return "Error: n must be non-negative"
    
    if n == 0:
        return 0
    elif n == 1:
        return 1
    

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    
    return b


n = 7
print(f"Fibonacci({n}) = {fibonacci(n)}")


#10

def unique_elements(nums):
    unique_list = []
    
    for num in nums:
        if num not in unique_list:
            unique_list.append(num)
    
    return unique_list


nums = [1, 2, 2, 3, 3, 3, 4]
print(f"Original list: {nums}")
print(f"Unique elements: {unique_elements(nums)}")  


#11

def count_digits(num):

    if num == 0:
        return 1
    
    
    num = abs(num)
    
    count = 0
    while num > 0:
        num //= 10  
        count += 1
    
    return count


num = 12345
print(f"Number: {num}")
print(f"Number of digits: {count_digits(num)}")  


#12


def reverse_list(nums):
    reversed_nums = []
    
    
    for i in range(len(nums) - 1, -1, -1):
        reversed_nums.append(nums[i])
    
    return reversed_nums


nums = [1, 2, 3, 4]
print(f"Original list: {nums}")
print(f"Reversed list: {reverse_list(nums)}")


#13

def sum_even_numbers(nums):
    total = 0
    
    for num in nums:
        if num % 2 == 0:  
            total += num
    
    return total


nums = [1, 2, 3, 4, 5, 6]
print(f"List: {nums}")
print(f"Sum of even numbers: {sum_even_numbers(nums)}")