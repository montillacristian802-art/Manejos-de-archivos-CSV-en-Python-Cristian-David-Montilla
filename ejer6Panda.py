import pandas as pd

estudiante = pd.read_csv("estudiantes.csv")

mayorEdad = estudiante.max()

print(mayorEdad)