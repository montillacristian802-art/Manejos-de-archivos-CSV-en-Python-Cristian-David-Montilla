import pandas as pd

estudiante = pd.read_csv("estudiantes.csv")

EdadSup21 = estudiante[(estudiante['sexo']== "Femenino") & (estudiante["edad"]> 21)]

print(EdadSup21)