# Your code here
def all_digits_even():
    final_list = []
    for x in range(1000, 3001, 1):
        if x % 2 == 0:
          final_list.append(x)  
    return final_list

print(all_digits_even())