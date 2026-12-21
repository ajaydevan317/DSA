#Find the Second Largest Element EasyArray Problem Statement:
#Given a list of integers, find the second-largest unique element without using the built-in sort() or sorted() functions.
#Input:
#numbers = [10, 5, 20, 8, 20, 15]
#Expected Output:
#15
def second_largest(numbers):
    first = second = float('-inf') 
    unique_numbers = set(numbers)

    for num in unique_numbers:
        if num > first:
            second = first
            first = num
        elif num > second:
            second = num

    return second if second != float('-inf') else None
numbers = [10, 5, 20, 8, 20, 15]

result = second_largest(numbers)

print("Second largest number:", result)