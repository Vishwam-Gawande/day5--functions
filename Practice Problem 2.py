# WAF to print the elements of a list in a single line. ( list is the parameter)


cities = ["delhi", "gurgao", "noida", "pune", "mumbai", "chennai"]
heroes = ["thor", "ironman", "captain america", "shaktiman"]

def print_len(list):
    print(len(list))

def print_list(list):
    for item in list:
        print(item, end=" ")

print_list(cities)
print()