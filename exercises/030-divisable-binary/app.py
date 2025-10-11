# Your code here
list_binary = "0100,0011,1010,1001"
def divisible_binary(binary_string):
    final_list = list_binary.split(",")
    for i in final_list:
        x = int(i,2)
        if x%5 == 0:
            print(i)
divisible_binary(list_binary)