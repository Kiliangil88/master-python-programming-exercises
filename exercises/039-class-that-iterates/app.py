# Your code here
class Divisible7:
    def __init__(self,n):
        self.n = n
    def generate_divisible_7(self):
        for i in range(self.n + 1):
            if i % 7 == 0:
                yield i
n_value = 50
divisible_7_iterator = Divisible7(n_value)
for num in divisible_7_iterator.generate_divisible_7():
    print(num)
