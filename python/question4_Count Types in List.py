my_list = [10, 20.5, "Python", False, 50 ]

int_count = 0
str_count = 0
float_count = 0
bool_count = 0

for item in my_list:
    if isinstance(item, int):
        int_count += 1
    elif isinstance(item, str):
        str_count += 1
    elif isinstance(item, float):
        float_count += 1
    elif isinstance(item, bool):
        bool_count += 1

print("Integers:", int_count)
print("Strings:", str_count)
print("Floats:", float_count)
print("Booleans:", bool_count)


# Checking Data Type (isinstance())

# isinstance() checks the type of a value.

# Syntax:
# isinstance(object, datatype)

# Returns:

# True → if object belongs to datatype

# False → otherwise