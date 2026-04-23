# Programa 6
# Lucia Ramos

nombre = input("¿Cual es tu nombre?: ")
genero = input(" indica tu sexo (M o H)")

if genero == "M":
    if nombre.lower() < "m":
        grupo = "A"
    else:
        grupo = "B"
else:
    if nombre.lower() > "n":
        grupo = "A"
    else:
        grupo = "B"
print("Tu grupo es", grupo)