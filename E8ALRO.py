# Programa  8
# Lucia Ramos

puntuacion = float(input("ingrese la puntuacion que ha recibido:"))
dinero = puntuacion * 2400

if puntuacion == 0.0:
    print("Su calificacion es inaceptable.No podra recibir dinero ")
elif puntuacion == 0.4:
    print("Su puntuacion es aceptable, Recibira la cantidad de: Q", dinero)
elif puntuacion >= 0.6:
    print("Su puntuacion es Meritoria, recibira la cantidad de: Q", dinero)
else:
    print("Esta calificacion no entra el el rango")
