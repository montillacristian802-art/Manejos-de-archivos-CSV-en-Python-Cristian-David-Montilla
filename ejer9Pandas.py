import pandas as pd

estudiantes = pd.read_csv("estudiantes.csv")

while True:
    print("__MENÚ__")
    print("1. Mostrar los 10 primeros estudiantes")
    print("2. Promedio superior a 4.2")
    print("3. Sexo determinado y edad > 21")
    print("4. Promedio del promedio por sexo")
    print("5. Estudiante de mayor edad")
    print("6. Edad 20 o promedio > 4.5")
    print("7. Generar archivo alto_rendimiento.csv")
    print("8. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        print(estudiantes.head(10))

    elif opcion == "2":
        print(estudiantes[estudiantes['promedio'] > 4.2])

    elif opcion == "3":
        sexo = input("Ingrese sexo: ")
        print(estudiantes[(estudiantes['sexo'] == sexo) & (estudiantes["edad"] > 21)])

    elif opcion == "4":
        sexo = input("Ingrese sexo: ")
        print(estudiantes[estudiantes['sexo'] == sexo]['promedio'].mean())

    elif opcion == "5":
        mayor = estudiantes[estudiantes["edad"] == estudiantes["edad"].max()]
        print(mayor)

    elif opcion == "6":
        print(estudiantes[(estudiantes["edad"] == 20) | (estudiantes["promedio"] > 4.5)])

    elif opcion == "7":
        alto = estudiantes[estudiantes["promedio"] > 4.5]
        alto.to_csv("alto_rendimiento.csv", index=False)
        print("Archivo generado")

    elif opcion == "8":
        break

    else:
        print("Opción no válida")