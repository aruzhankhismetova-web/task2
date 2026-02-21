#1

def is_perfect_square(n):
    root = int(n ** 0.5)
    if root * root == n:
        return "Yes"
    else:
        return "No"


print(is_perfect_square(49))   
print(is_perfect_square(50))   
print(is_perfect_square(144)) 
print(is_perfect_square(10))   


#2


def is_prime_number(n):

    if n <= 1:
        return "No"
    
    
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:  
            return "No"
    
    return "Yes"

print(is_prime_number(13))   
print(is_prime_number(49))  

#3

def remove_consecutive_duplicates(nums):
    if not nums:  
        return []
    
    result = [nums[0]]  
    
    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:  
            result.append(nums[i])
    
    return result


print(remove_consecutive_duplicates([1, 1, 2, 2, 2, 3, 3]))  
print(remove_consecutive_duplicates([5, 5, 5, 5]))


#4

def last_element_leq_b(nums, b):
    
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] <= b:
            return i + 1  
    return -1  

print(last_element_leq_b([3, 7, 2, 5], 4))    
print(last_element_leq_b([1, 2, 3, 4, 5], 3))


#5


def reverse_sublist(nums, l, r):  
    
    result = nums.copy()

    start, end = l - 1, r
    result[start:end] = result[start:end][::-1]
    return result

print(reverse_sublist([1, 2, 3, 4, 5], 2, 4))  
print(reverse_sublist([10, 20, 30, 40], 1, 4))



#6

def remove_consecutive_duplicates(nums):
    if not nums:
        return []
    
    result = [nums[0]]
    
    for i in range(1, len(nums)):
        if nums[i] != nums[i-1]:
            result.append(nums[i])
    
    return result


print(remove_consecutive_duplicates([1, 1, 2, 2, 3]))  
print(remove_consecutive_duplicates([5, 5, 5]))        
print(remove_consecutive_duplicates([1, 2, 2, 3, 3, 3, 4]))


#7


def count_lower_upper(s):
    
    lowercase = 0
    uppercase = 0
    
    for char in s:
        if char.islower():
            lowercase += 1
        elif char.isupper():
            uppercase += 1
    
    return lowercase, uppercase

s = "HelloWorld"
lower, upper = count_lower_upper(s)
print(lower, upper)  

print(f"{lower} {upper}")  


#8

def convert_to_uppercase(s):
    result = ""
    for char in s:
    
        if 'a' <= char <= 'z':
            result += chr(ord(char) - 32)
        else:
            result += char
    return result

s = "HelloWorld"
print(convert_to_uppercase(s))  


#9

def is_palindrome(s):
    length = len(s)
    for i in range(length // 2):
    
        if s[i] != s[length - 1 - i]:
            return "NO"
    return "YES"

s = "radar"
print(is_palindrome(s))  

#Examples
test_cases = ["level", "hello", "Racecar", "Aba", "12321"]
for test in test_cases:
    print(f"{test}: {is_palindrome(test)}")
