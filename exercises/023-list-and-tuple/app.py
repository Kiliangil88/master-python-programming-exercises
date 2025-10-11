# Your code here
def list_and_tuple(*nums):
    new_list = [str(num) for num in nums]
    new_tuple = tuple(new_list) 
    return new_list, new_tuple

final_list, final_tuple = list_and_tuple(5, 4, 13, 24, 45)
print(final_list)
print(final_tuple)
