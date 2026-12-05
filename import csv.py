import csv

def verificar_limites(archivo_entrada, archivo_reporte):
    errores = []

    with open(archivo_entrada, mode="r", encoding="utf-8") as f:
        lector = csv.DictReader(f)
        
        for fila in lector:
            texto_meta = fila["target"]
            limite = int(fila["max_chars"])
            largo_actual = len(texto_meta)

            if largo_actual > limite:
                exceso = largo_actual - limite
                errores.append({
                    "id": fila["id"],
                    "target": texto_meta,
                    "largo_actual": largo_actual,
                    "max_chars": limite,
                    "exceso": exceso
                })

    if errores:
        columnas = ["id", "target", "largo_actual", "max_chars", "exceso"]
        with open(archivo_reporte, mode="w", encoding="utf-8", newline="") as f:
            escritor = csv.DictWriter(f, fieldnames=columnas)
            escritor.writeheader()
            escritor.writerows(errores)
        print(f"Se encontraron {len(errores)} errores. Reporte guardado en {archivo_reporte}.")
    else:
        print("¡Todo perfecto! Ninguna cadena excede el límite.")

verificar_limites("strings_ui.csv", "reporte_errores.csv") 