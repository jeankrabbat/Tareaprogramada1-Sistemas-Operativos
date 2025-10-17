DURACION_ETAPA = 20
CANTIDAD_INSTRUCCIONES = [1000, 5000, 10000, 15000, 25000]
CANTIDADES_ETAPAS = [5, 6, 8, 10]

class Resultado:
    def __init__(self, num_instrucciones, num_etapas,
                 tiempo_total_sin, tiempo_promedio_sin,
                 tiempo_total_con, tiempo_promedio_con,
                 aceleracion):
        self.num_instrucciones = num_instrucciones
        self.num_etapas = num_etapas
        self.tiempo_total_sin = tiempo_total_sin
        self.tiempo_promedio_sin = tiempo_promedio_sin
        self.tiempo_total_con = tiempo_total_con
        self.tiempo_promedio_con = tiempo_promedio_con
        self.aceleracion = aceleracion

    def __str__(self):
        return (f"Instrucciones: {self.num_instrucciones}, Etapas: {self.num_etapas}, "
                f"Tiempo sin: {self.tiempo_total_sin} ms, Prom sin: {self.tiempo_promedio_sin:.2f} ms, "
                f"Tiempo con: {self.tiempo_total_con} ms, Prom con: {self.tiempo_promedio_con:.2f} ms, "
                f"Aceleración: {self.aceleracion:.2f}x")

def simular_sin_segmentacion(num_instrucciones, num_etapas, duracion_etapa_ms=DURACION_ETAPA):
    ciclos_totales = num_instrucciones * num_etapas
    return ciclos_totales * duracion_etapa_ms

def simular_con_segmentacion(num_instrucciones, num_etapas, duracion_etapa_ms=DURACION_ETAPA):
    etapas_pipeline = [None] * num_etapas
    siguiente_instruccion = 0
    completadas = 0
    ciclos = 0

    while completadas < num_instrucciones:
        ciclos += 1

        if etapas_pipeline[-1] is not None:
            completadas += 1
            etapas_pipeline[-1] = None

        for i in range(num_etapas - 2, -1, -1):
            if etapas_pipeline[i] is not None and etapas_pipeline[i + 1] is None:
                etapas_pipeline[i + 1] = etapas_pipeline[i]
                etapas_pipeline[i] = None

        if siguiente_instruccion < num_instrucciones and etapas_pipeline[0] is None:
            etapas_pipeline[0] = siguiente_instruccion
            siguiente_instruccion += 1

    return ciclos * duracion_etapa_ms

def ejecutar_simulaciones():
    resultados = []
    for num_inst in CANTIDAD_INSTRUCCIONES:
        for num_etapas in CANTIDADES_ETAPAS:
            tiempo_sin = simular_sin_segmentacion(num_inst, num_etapas)
            tiempo_con = simular_con_segmentacion(num_inst, num_etapas)
            promedio_sin = tiempo_sin / num_inst
            promedio_con = tiempo_con / num_inst
            aceleracion = tiempo_sin / tiempo_con

            resultados.append(
                Resultado(
                    num_instrucciones=num_inst,
                    num_etapas=num_etapas,
                    tiempo_total_sin=tiempo_sin,
                    tiempo_promedio_sin=promedio_sin,
                    tiempo_total_con=tiempo_con,
                    tiempo_promedio_con=promedio_con,
                    aceleracion=aceleracion
                )
            )
    return resultados

def mostrar_resultados_en_tabla(resultados):
    print(f"{'Instrucciones':>13} | {'Etapas':>6} | {'Tiempo sin (ms)':>16} | {'Prom sin (ms)':>13} | {'Tiempo con (ms)':>16} | {'Prom con (ms)':>13} | {'Aceleración':>12}")
    print("-" * 108)
    for r in resultados:
        print(f"{r.num_instrucciones:13d} | {r.num_etapas:6d} | {r.tiempo_total_sin:16,d} | {r.tiempo_promedio_sin:13.2f} | {r.tiempo_total_con:16,d} | {r.tiempo_promedio_con:13.2f} | {r.aceleracion:12.2f}")

if __name__ == "__main__":
    resultados = ejecutar_simulaciones()
    mostrar_resultados_en_tabla(resultados)

