"""
how do we swap two numbers inside two variables without using a third variable?
lets try

1st method is: by manually making a swap function and the return b, a shenanigan
"""

"""
def swap(a,b):
    return b, a

    
variable_1 = 10
variable_2 = 30



print("value of variable 1 before swap: ", variable_1)
print("value of variable 2 before swap: ", variable_2)


swapped_var1, swapped_var2 = swap(variable_1,variable_2)


print("value of variable 1 after swap: ", swapped_var1)
print("value of variable 2 after swap: ", swapped_var2)
"""

"""
2nd method is a, b = b, a   also known as tuple unpacking (from geeksofgeeks)

"""

"""
a = 10
b = 20
print(a,b)
a, b = b, a
print(a,b)
"""

"""
3rd method is arithmetic operators 

"""

"""
a = 10
b = 20

print(a,b)

b = b - a
a = a + b


print(a,b)

"""

"""
4th method is bitwise operator XOR (for integers)
"""

"""
a = 10
b = 20

print(a,b)

a = a ^ b
b = a ^ b
a = a ^ b

print(a,b)

"""


#the google searches i did for this problem
#https://www.google.com/search?q=swap+function+python3&oq=swap+function+python3&gs_lcrp=EgZjaHJvbWUyBggAEEUYOdIBCDU5MDlqMGo3qAIAsAIA&sourceid=chrome&source=chrome.ob&ie=UTF-8
#https://stackoverflow.com/questions/32518196/python-swap-function-new-to-programming
#https://stackoverflow.com/questions/14836228/is-there-a-standardized-method-to-swap-two-variables-in-python
#https://programiz.pro/code-visualizer/python?type=swap_numbers
#https://www.geeksforgeeks.org/python/python-program-to-swap-two-variables/
#https://www.programiz.com/python-programming/examples/swap-variables
#https://www.geeksforgeeks.org/dsa/swap-two-numbers/
#https://www.google.com/search?q=what+is+XOR&oq=what+is+XOR&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIHCAEQABiABDIHCAIQABiABDIHCAMQABiABDIMCAQQABgUGIcCGIAEMgwIBRAAGBQYhwIYgAQyBwgGEAAYgAQyBwgHEAAYgAQyBwgIEAAYgAQyBwgJEAAYgATSAQgxOTk2ajBqN6gCALACAA&sourceid=chrome&source=chrome.ob&ie=UTF-8
#https://www.geeksforgeeks.org/software-engineering/bitwise-xor-operator-in-programming/
#https://www.google.com/search?q=how+is+10+%5E+20+%3D+30&oq=how+is+10+%5E+20+%3D+30&gs_lcrp=EgZjaHJvbWUyBggAEEUYOTIICAEQABgWGB4yDQgCEAAYhgMYgAQYigUyDQgDEAAYhgMYgAQYigUyDQgEEAAYhgMYgAQYigXSAQg2MDU3ajBqN6gCALACAA&sourceid=chrome&source=chrome.ob&ie=UTF-8
