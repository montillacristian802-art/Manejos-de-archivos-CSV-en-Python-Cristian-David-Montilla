import pandas as pd

estudiantes = pd.read_csv("estudiantes.csv")

cantidad = estudiantes[estudiantes['promedio']>4.0]

cantidad.to_csv("alto_rendimiento.csv", index=False)
print("Archivo generado correctamente")