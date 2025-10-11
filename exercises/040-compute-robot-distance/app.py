# Your code here
def compute_robot_distance(movimiento):
    x , y = 0 , 0
    for i in movimiento: 
        dirección, pasos = i.split()
        pasos = int(pasos)
        if dirección == "UP":
            y += pasos
        elif dirección == "DOWN":
            y -= pasos
        elif dirección == "LEFT":
            x -= pasos
        else:
            x += pasos
    distancia = (x**2 + y**2)**0.5    
    return round(distancia)
print(compute_robot_distance(["UP 5", "DOWN 3", "LEFT 3", "RIGHT 2"]))