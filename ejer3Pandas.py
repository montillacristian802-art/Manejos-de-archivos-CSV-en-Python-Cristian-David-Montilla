import pandas as pd

estudiantes = pd.read_csv("estudiantes.csv")
resultado = estudiantes[estudiantes["promedio"] > 4.2]
print(resultado)