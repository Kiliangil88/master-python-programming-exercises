# Complete the function to return the swapped digits of a given two-digit integer
def swap_digits(num):
  aux = str(num)[1] + str(num)[0]
  inverted = int(aux)
  return inverted
   
# Invoke the function with any two-digit integer as its argument
print(swap_digits(97))
