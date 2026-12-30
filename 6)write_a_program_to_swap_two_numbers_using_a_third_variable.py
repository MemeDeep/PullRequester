"""
how do we swap two numbers inside two variables using a third variable?
lets try

done, what we learned is to declare without initializing, just do var_name = None
"""

variable_1 = 10
variable_2 = 30

swap_variable = None

print("value of variable 1 before swap: ", variable_1)
print("value of variable 2 before swap: ", variable_2)
print("value of swap variable before swap: ", swap_variable)

swap_variable = variable_1

variable_1 = variable_2

variable_2 = swap_variable

print("value of variable 1 after swap: ", variable_1)
print("value of variable 2 after swap: ", variable_2)
print("value of swap variable after swap: ", swap_variable)