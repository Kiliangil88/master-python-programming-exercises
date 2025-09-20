# Your code here
def net_amount(transaction):
    separated_transactions = transaction.split()
    total = 0
    for i in range(0, len(separated_transactions), 2):
        if separated_transactions[i] == 'D':
            total += int(separated_transactions[i+1])
        else:
            total -= int(separated_transactions[i+1])
    return total
print(net_amount("D 300 D 300 W 200 D 100")) 
