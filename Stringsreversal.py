#string reversal methods

# Method 1: Using slicing
str = "My name is Paulette"
reverse_slicing = str[::-1]
print(reverse_slicing)

# Method 2: Using a loop
def reverse_string(s): 
    reversed_str = "My name is Paulette" 
    for char in s: 
        reversed_str = char + reversed_str 
    return reversed_str
str = "My name is Paulette"
reverse_loop = reverse_string(str)
print(reverse_loop)

# Method 3: Using the reversed() + join()
def reverse_builtin(s):
    return ''.join(reversed(s))
str = "My name is Paulette"
reverse_builtin = reverse_builtin(str)
print(reverse_builtin)

#using recursion
def reverse_recursive(s):
    if len(s) <= 1:
        return s
    else:
        return reverse_recursive(s[1:]) + s[0]

str = "My name is Paulette"
reverse_recursive = reverse_recursive(str)
print(reverse_recursive)

