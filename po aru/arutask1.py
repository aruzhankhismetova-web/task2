#1
def find_magic_pair(numbers, target):
    seen = set() 

    for num in numbers:
        need = target - num    
        if need in seen:       
            return [need, num]
        seen.add(num)

    return []  


sample = [3, 4, -1, 10, 12]
target = 2

print(find_magic_pair(sample, target))   



#2
def reverse_number(n: int) -> int:
    reversed_num = 0
    while n > 0:
        last_digit = n % 10
        reversed_num = reversed_num * 10 + last_digit
        n = n // 10
    return reversed_num


sample = 130
print(reverse_number(sample))



#3


nums = list(map(int, input("Please, provide a number list, separated with spaces. \n").split()))


def first_duplicate(numbers):
    nums = numbers.copy()
    
    for i in range(len(nums)):
    
        index = abs(nums[i]) - 1
        
        
        if nums[index] < 0:
            return abs(nums[i])
        
        
        nums[index] = -nums[index]
    
    return -1  

result = first_duplicate(nums)
print(f"First duplicate: {result}")



#4

def roman_to_int(roman: str) -> int:
    
    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    total = 0
    n = len(roman)
    
    for i in range(n):
        
        current_value = roman_values[roman[i]]
        
        if i + 1 < n and roman_values[roman[i + 1]] > current_value:
            total -= current_value
        else:
            total += current_value
    
    return total


sample = "XIX"
print(roman_to_int(sample))  



#5

def find_smallest(numbers):
    
    if not numbers:
        return None
    
    
    smallest = numbers[0]
    
    
    for num in numbers:
        
        if num < smallest:
            smallest = num
    
    return smallest


sample = [3, 4, -1, 10, 12]
print(find_smallest(sample))  




