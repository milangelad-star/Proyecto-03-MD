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