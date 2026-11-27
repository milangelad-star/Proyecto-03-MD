# Grupo A: Botón de pago estándar | Grupo B: Botón de pago simplificado

# Datos en diccionario 
grupo_a = [
{"sesion_id": "A01", "clics": 4, "conversion": True, "tiempo_seg": 120},
{"sesion_id": "A02", "clics": 2, "conversion": False, "tiempo_seg": 45},
{"sesion_id": "A03", "clics": 1, "conversion": False, "tiempo_seg": 0},
{"sesion_id": "A04", "clics": 5, "conversion": True, "tiempo_seg": 180},
{"sesion_id": "A05", "clics": 3, "conversion": False, "tiempo_seg": 60},
{"sesion_id": "A06", "clics": 2, "conversion": False, "tiempo_seg": 30},
{"sesion_id": "A07", "clics": 4, "conversion": False, "tiempo_seg": 95},
{"sesion_id": "A08", "clics": 3, "conversion": True, "tiempo_seg": 110}
]
grupo_b = [
{"sesion_id": "B01", "clics": 3, "conversion": True, "tiempo_seg": 90},
{"sesion_id": "B02", "clics": 4, "conversion": True, "tiempo_seg": 105},
{"sesion_id": "B03", "clics": 1, "conversion": False, "tiempo_seg": 15},
{"sesion_id": "B04", "clics": 5, "conversion": True, "tiempo_seg": 140},
{"sesion_id": "B05", "clics": 2, "conversion": False, "tiempo_seg": 0},
{"sesion_id": "B06", "clics": 3, "conversion": True, "tiempo_seg": 85},
{"sesion_id": "B07", "clics": 4, "conversion": True, "tiempo_seg": 115},
{"sesion_id": "B08", "clics": 2, "conversion": False, "tiempo_seg": 40}
]


# Función para filtrar ruido técnico
def filtrar_ruido(sesiones):
    sesiones_validas = []
    sesiones_ruido = []

    for sesion in sesiones:
        if sesion["tiempo_seg"] > 0:
            sesiones_validas.append(sesion)
        else:
            sesiones_ruido.append(sesion)

    return sesiones_validas, sesiones_ruido

# Probamos la función con ambos grupos
a_validas, a_ruido = filtrar_ruido(grupo_a)
b_validas, b_ruido = filtrar_ruido(grupo_b)

print(f"Grupo A -> Total: {len(grupo_a)} | Válidas: {len(a_validas)} | Ruido: {len(a_ruido)}")
print("Sesiones descartadas en A:", a_ruido)
print("-" * 50)
print(f"Grupo B -> Total: {len(grupo_b)} | Válidas: {len(b_validas)} | Ruido: {len(b_ruido)}")
print("Sesiones descartadas en B:", b_ruido)

