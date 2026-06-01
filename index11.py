# Write a Python program to unzip a list of tuples into individual lists 


dataa = [(0, 'a'), (1, 'b'), (2, 'c')]

numbers, letters = zip(*dataa)

numbers = list(numbers)
letters = list(letters)

print("Numbers:", numbers)
print("Letters:", letters)