import pandas as pd

estudiante = pd.read_csv("estudiantes.csv")

EstFem = estudiante[estudiante['sexo']== "Femenino"]

print(f"Promedio de estudiantes femeninas: {EstFem['promedio'].mean()}")