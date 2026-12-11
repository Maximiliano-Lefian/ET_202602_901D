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
    print("===MENÚ===")
    print("1.Unidades por área")
    print("2.Búsqueda de equipos por rango de precio")
    print("3.Actualizar precio de equipo")
    print("4.Agregar equipo")
    print("5.Eliminar equipo")
    print("6.Salir")
leer_opcion()