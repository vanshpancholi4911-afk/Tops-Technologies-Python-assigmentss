# Write a Python program to check whether a list contains a sublist. 


def contains_sublist(main_list, sub_list):
    n = len(main_list)
    m = len(sub_list)

    for i in range(n - m + 1):
        if main_list[i:i + m] == sub_list:
            return True
    return False

main_list = [1, 2, 3, 4, 5, 6]
sub_list = [3, 4, 5]

if contains_sublist(main_list, sub_list):
    print("The list contains the sublist.")
else:
    print("The list does not contain the sublist.")
    