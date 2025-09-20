# Your code here
def square_odd_numbers(list_impares):
    separated_list = list_impares.split(",")
    final_list = []
    for i in separated_list:
        i = int(i)
        if i%2 != 0:
            final_list.append(i**2)
    return final_list
print(square_odd_numbers("1,2,3,4,5,6,7,8,9"))