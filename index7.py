# Program to find Greatest Common Divisor of two numbers. 
# For example, the GCD of 20 and 28 is 4 and GCD of 98 and 56 is 14. 



a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b

print("GCD =", a)