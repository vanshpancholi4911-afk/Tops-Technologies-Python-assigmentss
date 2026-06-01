# Write a Python program to find the second smallest number in a list.  

numbers = [12, 5, 8, 20, 3, 15]


unique_numbers = sorted(set(numbers))

if len(unique_numbers) >= 2:
    print("Second smallest number:", unique_numbers[1])
else:
    print("The list does not have a second smallest number.")