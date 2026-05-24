# =====================================================
# Evaluación Final POA - Problema 1
# Clasificación de compromiso de sesiones de clientes
# =====================================================

sesiones_clientes = [
    [1001, 250, 12],
    [1002, 45, 2],
    [1003, 120, 5],
    [1004, 200, 7],
    [1005, 30, 10],
    [1006, 190, 9]
]

def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

print("=== INFORME DE COMPROMISO DE SESIONES DE CLIENTES ===")
print(f"{'ID Cliente':<12} {'Duración (s)':<15} {'Clics':<8} {'Clasificación'}")
print("-" * 50)

for sesion in sesiones_clientes:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    clasificacion = clasificar_compromiso(duracion, clics)
    print(f"{id_cliente:<12} {duracion:<15} {clics:<8} {clasificacion}")

print("-" * 50)
print("Análisis completado. Fin del informe.")