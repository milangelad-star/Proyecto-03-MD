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


# Función para filtrar ruido técnico. Paso 1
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

# Comparar Metricas claves Paso 2
# crear una función reutilizable para calcular métricas sobre sesiones válidas

def calcular_metricas(sesiones_validas):
    total = len(sesiones_validas)
    if total == 0:
        return {
            "sesiones_validas": 0,
            "tasa_conversion": 0.0,
            "promedio_clics": 0.0,
            "tiempo_medio": 0.0,
        }

    conversiones = sum(1 for sesion in sesiones_validas if sesion["conversion"])
    total_clics = sum(sesion["clics"] for sesion in sesiones_validas)
    total_tiempo = sum(sesion["tiempo_seg"] for sesion in sesiones_validas)

    return {
        "sesiones_validas": total,
        "tasa_conversion": conversiones / total,
        "promedio_clics": total_clics / total,
        "tiempo_medio": total_tiempo / total,
    } 
    
    # Probamos con ambos grupos filtrados
metricas_a = calcular_metricas(a_validas)
metricas_b = calcular_metricas(b_validas)

for nombre, m in [("Grupo A (Estándar)", metricas_a), ("Grupo B (Simplificado)", metricas_b)]:
    print(f"\n=== {nombre} ===")
    print(f"Sesiones válidas : {m['sesiones_validas']}")
    print(f"Tasa conversión  : {m['tasa_conversion']:.2%}")
    print(f"Promedio clics   : {m['promedio_clics']:.2f}")
    print(f"Tiempo medio     : {m['tiempo_medio']:.2f} seg")
    
    
        
# Aplicar regla de desición. Paso 3
# Función para la regla de decisión (+10 % relativo respecto a A) 
def recomendar_cambio(metricas_a, metricas_b, umbral=0.10):
    tasa_a = metricas_a["tasa_conversion"]
    tasa_b = metricas_b["tasa_conversion"]

    if tasa_a == 0:
        return 0.0, False, "No es posible calcular mejora relativa porque la tasa de A es 0 %."

    mejora_relativa = (tasa_b - tasa_a) / tasa_a
    aprobar_b = mejora_relativa >= umbral

    if aprobar_b:
        mensaje = (
            f"RECOMENDACIÓN: Lanzar el Grupo B (botón simplificado). "
            f"Mejora la conversión un {mejora_relativa:.2%} (supera el +{umbral:.0%})."
        )
    else:
        mensaje = (
            f"RECOMENDACIÓN: Mantener el Grupo A (botón estándar). "
            f"La variación es {mejora_relativa:+.2%} (no alcanza el +{umbral:.0%})."
        )

    return mejora_relativa, aprobar_b, mensaje


# Evaluamos la decisión final
mejora, aprobar_b, mensaje_decision = recomendar_cambio(metricas_a, metricas_b, umbral=0.10)

print("\n=== DECISIÓN DEL TEST A/B ===")
print(mensaje_decision)