# Tarea Programada 1 – Simulación de Segmentación de Instrucciones (Pipeline)

**Curso:** Sistemas Operativos  
**Estudiante:** Jean Carlo Rabbat Sanchez

## Descripción general

Esta tarea simula el funcionamiento de un procesador con y sin segmentación (pipeline) para comparar su rendimiento al ejecutar diferentes cantidades de instrucciones (1000, 5000, 10000, 15000 y 25000) y distintos números de etapas (5, 6, 8 y 10).

Cada etapa tiene una duración de 20 milisegundos, y se evalúan ambos modos de ejecución:

- **Sin segmentación:** cada instrucción debe completar todas las etapas antes de que la siguiente comience.  
- **Con segmentación (pipeline):** las instrucciones avanzan en paralelo por diferentes etapas del procesador, optimizando el uso de los recursos.

## Resumen del resultado

La simulación confirma que la segmentación de instrucciones si mejora significativamente el rendimiento del procesador, ya que tras el llenado inicial del pipeline cada ciclo del reloj completa una instruccion, lo cual permite que se ejecuten varias tareas simultaneamente en distintas etapas, por lo contrato, en la ejecución sin un pipeline, cada instruccion espera a que la anterior finalice sus etapas 
En cambio, en la ejecución secuencial (sin pipeline), cada instrucción debe esperar a que la anterior finalice todas sus etapas.
En conclusión, los resultados demuestran que la segmentación permite un procesamiento más rápido, eficiente y escalable, especialmente al ejecutar grandes volúmenes de instrucciones.

## Ejecución del programa

Para ejecutar el simulador:

```bash
python simulacion.py
