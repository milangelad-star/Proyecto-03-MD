# Nombre del proyecto

Simulador de Decisión para A/B Testing

## OBJETIVO DE NEGOCIO

Ayudar al equipo de producto a decidir con datos si conviene lanzar un nuevo diseño del botón de pago (Grupo B) o mantener el actual (Grupo A).

## QUÉ DEBE HACER TU CÓDIGO (GUÍA DE TRABAJO)

-**Filtrar ruido técnico:** Excluir o separar las sesiones con "tiempo_seg" igual a 0 (rebotes accidentales) antes de evaluar el comportamiento real.
-**Comparar métricas clave:** Crear una función reutilizable que reciba cualquiera de los dos grupos y calcule su tasa de conversión (conversiones / sesiones válidas), su promedio de clics y su tiempo medio en página.
-**Aplicar regla de decisión:** Comparar ambos resultados y programar una recomendación automática: solo recomendar el cambio al Grupo B si mejora la tasa de conversión en al menos un 10 % respecto al Grupo A.


## DATASET SIMULADO (PYTHON PURO)

```bash
python simulador.py

```

## RRESULTADOS OBTENIDOS

| Métrica (sesiones válidas) | Grupo A (Botón estándar) | Grupo B (Botón simplificado) |
| :--- | :---: | :---: |
| **Sesiones válidas** | 7 | 7 |
| **Tasa de conversión** | 42.86% | 71.43% |
| **Promedio de clics** | 3.29 | 3.14 |
| **Tiempo medio en página** | 91.43 seg | 84.29 seg |

> **Decisión automática:** Lanzar el **Grupo B** (botón simplificado). La tasa de conversión mejora un **+66.67%** respecto al Grupo A, superando el umbral mínimo del **+10%**.

### Salida en consola al ejecutar

```text
Grupo A -> Total: 8 | Válidas: 7 | Ruido: 1
Sesiones descartadas en A: [{'sesion_id': 'A03', 'clics': 1, 'conversion': False, 'tiempo_seg': 0}]
--------------------------------------------------
Grupo B -> Total: 8 | Válidas: 7 | Ruido: 1
Sesiones descartadas en B: [{'sesion_id': 'B05', 'clics': 2, 'conversion': False, 'tiempo_seg': 0}]

=== Grupo A (Estándar) ===
Sesiones válidas : 7
Tasa conversión  : 42.86%
Promedio clics   : 3.29
Tiempo medio     : 91.43 seg

=== Grupo B (Simplificado) ===
Sesiones válidas : 7
Tasa conversión  : 71.43%
Promedio clics   : 3.14
Tiempo medio     : 84.29 seg

=== DECISIÓN DEL TEST A/B ===
RECOMENDACIÓN: Lanzar el Grupo B (botón simplificado). Mejora la conversión un 66.67% (supera el +10%). 

````

**MD **

