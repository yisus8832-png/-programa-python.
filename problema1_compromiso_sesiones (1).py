"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 1: Nivel de compromiso de sesiones de clientes
"""

# ---------------------------------------------------------------
# Datos iniciales: matriz con las sesiones
# Formato por fila: [ID del cliente, Duración (segundos), Número de clics]
# ---------------------------------------------------------------
sesiones = [
    [101, 240, 12],
    [102, 45, 10],
    [103, 120, 5],
    [104, 200, 2],
    [105, 300, 9],
    [106, 90, 4],
    [107, 180, 8],
]


# ---------------------------------------------------------------
# Módulo: función que clasifica el compromiso de una sesión
# ---------------------------------------------------------------
def clasificar_compromiso(duracion, clics):
    """Devuelve 'Alto', 'Bajo' o 'Medio' según la duración y los clics."""
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"


# ---------------------------------------------------------------
# Programa principal: recorre la matriz y muestra el informe
# ---------------------------------------------------------------
def mostrar_informe(matriz):
    print("=" * 40)
    print("   INFORME DE COMPROMISO DE SESIONES")
    print("=" * 40)
    print(f"{'ID Cliente':<15}{'Compromiso':<15}")
    print("-" * 40)

    for fila in matriz:
        id_cliente = fila[0]
        duracion = fila[1]
        clics = fila[2]
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<15}{nivel:<15}")

    print("=" * 40)


mostrar_informe(sesiones)
