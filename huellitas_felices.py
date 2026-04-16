# -----------------------------------------
# PROYECTO: Huellitas Felices
# Análisis de satisfacción de clientes
# -----------------------------------------

import random


def simular_atenciones():
    """
    Genera 200 registros de atención simulados.
    Cada registro es un diccionario y todos se almacenan en una lista.
    """

    servicios = [
        "Baño",
        "Vacunación",
        "Consulta general",
        "Desparasitación",
        "Corte de uñas"
    ]

    clientes = [
        "Laura Gómez", "Carlos Pérez", "Ana Martínez", "Juan Rodríguez",
        "Sofía López", "María Torres", "Andrés Ramírez", "Valentina Cruz"
    ]

    mascotas = ["Max", "Luna", "Rocky", "Bella", "Toby", "Milo", "Nala"]

    atenciones = []

    for i in range(1, 201):
        atencion = {
            "id": i,
            "cliente": random.choice(clientes),
            "mascota": random.choice(mascotas),
            "servicio": random.choice(servicios),
            "costo": random.randint(30000, 120000),
            "calificacion": round(random.uniform(1, 5), 1)
        }

        atenciones.append(atencion)

    return atenciones


def calcular_promedio(atenciones):
    """
    Calcula el promedio general de las calificaciones.
    """

    suma = 0

    for atencion in atenciones:
        suma += atencion["calificacion"]

    promedio = suma / len(atenciones)
    return promedio


def clasificar_calificacion(calificacion):
    """
    Clasifica una calificación según la escala definida.
    """

    if calificacion >= 4.5:
        return "Excelente"
    elif calificacion >= 3.5:
        return "Buena"
    elif calificacion >= 2.5:
        return "Regular"
    else:
        return "Crítica"


def contar_clasificaciones(atenciones):
    """
    Cuenta cuántas atenciones hay por cada clasificación.
    """

    conteo = {
        "Excelente": 0,
        "Buena": 0,
        "Regular": 0,
        "Crítica": 0
    }

    for atencion in atenciones:
        categoria = clasificar_calificacion(atencion["calificacion"])
        conteo[categoria] += 1

    return conteo


def contar_servicios(atenciones):
    """
    Cuenta cuántas veces aparece cada servicio.
    """

    conteo_servicios = {}

    for atencion in atenciones:
        servicio = atencion["servicio"]

        if servicio in conteo_servicios:
            conteo_servicios[servicio] += 1
        else:
            conteo_servicios[servicio] = 1

    return conteo_servicios


def servicio_mejor_calificado(atenciones):
    """
    Identifica el servicio con mejor promedio de calificación.
    """

    suma_calificaciones = {}
    conteo_servicios = {}

    for atencion in atenciones:
        servicio = atencion["servicio"]
        calificacion = atencion["calificacion"]

        if servicio in suma_calificaciones:
            suma_calificaciones[servicio] += calificacion
            conteo_servicios[servicio] += 1
        else:
            suma_calificaciones[servicio] = calificacion
            conteo_servicios[servicio] = 1

    mejor_servicio = None
    mejor_promedio = 0

    for servicio in suma_calificaciones:
        promedio = suma_calificaciones[servicio] / conteo_servicios[servicio]

        if promedio > mejor_promedio:
            mejor_promedio = promedio
            mejor_servicio = servicio

    return mejor_servicio, mejor_promedio


def mostrar_resumen(atenciones):
    """
    Muestra en consola el resumen final del análisis.
    """

    print("🐾 HUELLITAS FELICES - RESUMEN DE SATISFACCIÓN 🐾\n")

    print(f"Total de registros generados: {len(atenciones)}")

    promedio = calcular_promedio(atenciones)
    print(f"Promedio general de satisfacción: {round(promedio, 2)}\n")

    clasificaciones = contar_clasificaciones(atenciones)
    print("Cantidad de atenciones por clasificación:")
    for categoria, cantidad in clasificaciones.items():
        print(f"  - {categoria}: {cantidad}")

    print()

    servicios = contar_servicios(atenciones)
    print("Cantidad de atenciones por servicio:")
    for servicio, cantidad in servicios.items():
        print(f"  - {servicio}: {cantidad}")

    print()

    mejor_servicio, mejor_promedio = servicio_mejor_calificado(atenciones)
    print(f"Servicio mejor calificado: {mejor_servicio} "
          f"(Promedio: {round(mejor_promedio, 2)})\n")

    print("Ejemplos de registros:")
    for i in range(5):
        print(atenciones[i])


atenciones = simular_atenciones()
mostrar_resumen(atenciones)