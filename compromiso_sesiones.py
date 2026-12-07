# Fase 5 - Problema 1: nivel de compromiso de sesiones

# funcion que clasifica una sesion
def clasificar(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# matriz: [id cliente, duracion en segundos, clics]
sesiones = [
    [101, 200, 12],
    [102, 45, 10],
    [103, 120, 2],
    [104, 90, 5],
    [105, 180, 9],
    [106, 300, 8],
    [107, 60, 3],
    [108, 30, 1]
]

print("INFORME DE COMPROMISO")
print("ID cliente - Clasificacion")

# recorro la matriz fila por fila
for fila in sesiones:
    id_cliente = fila[0]
    duracion = fila[1]
    clics = fila[2]

    resultado = clasificar(duracion, clics)

    print(id_cliente, "-", resultado)