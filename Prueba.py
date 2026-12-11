equipos = {
    "ME001" : ["Ecógrafo Digitl", "imagenologia", "Siemens", "avanzado", True, "MedTech"],
    "ME002" : ["Monitor ECG", "cardiologia", "Philips", "intermedio", False, "CardioSup"],
    "ME003" : ["Ventilado UDI", "neumologia", "Drager", "avanzado", True, "ClinicPro"],
    "ME004" : ["Tensiómetro Digital", "medicina_general", "Omron", "basico", False, "MedBasic"],
    "ME005" : ["Lámpara Quirúrgica", "cirugia", "Trumpf", "avanzado", True, "SurgeEquip"],
    "ME006" : ["Oxímetro Portátil", "medicina_general", "Masimo", "basico", False, "MedBasic"]
}

mantenimiento = {
    "ME001" : [250000, 3],
    "ME002" : [120000, 0],
    "ME003" : [380000, 2],
    "ME004" : [45000, 8],
    "ME005" : [290000, 1],
    "ME006" : [35000, 10],
}


def leer_opcion():
    while True:
        print("===MENÚ===")
        print("1.Unidades por área")
        print("2.Búsqueda de equipos por rango de precio")
        print("3.Actualizar precio de equipo")
        print("4.Agregar equipo")
        print("5.Eliminar equipo")
        print("6.Salir")
        try:
            op=int(input("Ingrese una opción: "))
            if op == 1:
                unidades_area()
            elif op == 2:
                print("opcion 2")
            elif op == 3:
                print("opcion 3")
            elif op == 4:
                print("opcion 4")
            elif op == 5:
                print("opcion 5")
            elif op == 6:
                print("Programa finalizado.")
                break
            else:
                print("Debe seleccionar una opción válida")
        except ValueError:
            print("Ingrese un valor entero positivo")
leer_opcion()

def unidades_area(equipos, mentenimiento, area):
    area=input("Ingrese el área médica: ").lower()
    print(f"El total de unidades disponibles es: {equipos} ")


def busqueda_precio(equipos, mantenimiento, p_min, p_max):
    print

def buscar_codigo(diccionario, codigo):
    print
def actualizar_precio(mantenimiento, codigo, nuevo_precio):
    print