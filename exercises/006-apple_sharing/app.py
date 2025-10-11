def apple_sharing(n,k):
  # Your code here
  repartidas = k//n
  cesta = k%n
  return repartidas, cesta
 

print(apple_sharing(6,50))
