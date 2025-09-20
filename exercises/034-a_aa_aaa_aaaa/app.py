# Your code here
def computed_value(number):
    number_string = str(number)
    list_integer = []
    number_include = ""
    for x in range(1, 5, 1):
       number_include = number_include + number_string
       list_integer.append(int(number_include))
    total = 0
    for x in list_integer:
        total += x
    return total
print(computed_value(9))
