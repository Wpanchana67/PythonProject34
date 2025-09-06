# Registro de temperaturas diarias con matriz 3D
# Dimensiones: [ciudad][semana][día]

# Datos de ejemplo (2 ciudades, 2 semanas, 7 días)
temperaturas = [
    [   # Ciudad 1
        [20, 22, 21, 23, 25, 24, 22],   # Semana 1
        [19, 21, 20, 22, 23, 21, 20]    # Semana 2
    ],
    [   # Ciudad 2
        [28, 30, 29, 27, 26, 28, 29],   # Semana 1
        [27, 28, 30, 29, 28, 27, 26]    # Semana 2
    ]
]

ciudades = ["Ciudad A", "Ciudad B"]

# Bucle anidado para recorrer la matriz y calcular promedios
for i in range(len(temperaturas)):  # Recorre ciudades
    print(f"\nPromedio de temperaturas en {ciudades[i]}:")
    for j in range(len(temperaturas[i])):  # Recorre semanas
        suma = 0
        for k in range(len(temperaturas[i][j])):  # Recorre días
            suma += temperaturas[i][j][k]
        promedio = suma / len(temperaturas[i][j])
        print(f"  Semana {j+1}: {promedio:.2f}°C")
