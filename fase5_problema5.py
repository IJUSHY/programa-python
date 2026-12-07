# Suma las horas de la semana y clasifica la jornada
def calcular_total_y_clasificar(fila):
    total= fila[1] + fila[2] + fila[3] + fila[4] + fila[5]
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return total, clasificacion

# Matriz: nombre y horas de lunes a viernes
horas = [
    ["Ana", 9, 9, 8, 10, 9],
    ["Luis", 8, 8, 8, 8, 8],
    ["Marta", 10, 9, 9, 8, 7],
    ["Carlos", 7, 7, 7, 7, 7],
]

# Recorre cada recurso y muestra su resultado
for fila in horas:
    total, clasificacion = calcular_total_y_clasificar(fila)
    print(fila[0], total, clasificacion)
