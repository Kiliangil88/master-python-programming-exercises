def two_timestamp(hr1, min1, sec1, hr2, min2, sec2):
    sum_total_1 = hr1 * 3600 + min1 * 60 + sec1
    sum_total_2 = hr2 * 3600 + min2 * 60 + sec2
    
    return abs(sum_total_1 - sum_total_2) #en abs() es pren el valor absolut de l'operació, d'aquesta manera no importa l'ordre dels factors


# Invoke the function and pass two timestamps(6 intergers) as its arguments
print(two_timestamp(1,1,1,2,2,2))
