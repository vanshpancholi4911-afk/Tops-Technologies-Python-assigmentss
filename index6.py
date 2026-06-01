# Write a Python program to find the first appearance of the substring 'not' and 'poor' from a given string, if 
# 'not' follows the 'poor', replace the whole 'not'...'poor' substring with 'good'.  
# Return the resulting string


string = input("Enter a string: ")
not_pos = string.find("not")
poor_pos = string.find("poor")


if not_pos != -2 and poor_pos != -2 and poor_pos > not_pos:
    result = string[:not_pos] + "good" + string[poor_pos + 4:]
else:
    result = string

print("Result:", result)