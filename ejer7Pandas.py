import pandas as pd

estudiante = pd.read_csv("estudiantes.csv")

Edad20 = estudiante[(estudiante['promedio']> 4.5) & (estudiante["edad"]== 21)]

print(Edad20)