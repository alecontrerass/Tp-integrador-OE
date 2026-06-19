#Trabajo Integrador Organización Empresarial
base_de_datos = {
    "LEGN001": {"nombre": "Alejo Contreras", "equipo": "Notebook Asus", "garantia": True},
    "LEGN002": {"nombre": "Lujan Riquelme", "equipo": "PC HP", "garantia": False},
    "LEGN003": {"nombre": "Tiziano Gargaglione", "equipo": "Notebook HP", "garantia": True},
}
contador_ticket = 1000

print("Bienvenido al Chatbot de soporte tecnico!")
legajo = input("Ingresá tu número de legajo (Ejemplo: LEGN001, LEGN002, LEGN003): ").upper()

if legajo in base_de_datos:
    nombre = base_de_datos[legajo]["nombre"]
    equipo = base_de_datos[legajo]["equipo"]
    garantia = base_de_datos[legajo]["garantia"]
    print(f"Hola {nombre}, tu equipo es: {equipo}")
else:
    print("Legajo no encontrado. Consultá con RRHH.")
    exit()

while True:
    print("\n¿En qué podemos ayudarte hoy?")
    print("1. Internet / Red")
    print("2. Hardware (teclado, pantalla, etc)")
    print("3. Software (programa, error en pantalla)")
    print("4. Salir")

    opcion = input("Escribí 1, 2, 3 o 4: ")

    if opcion == "1":
        print("Entendido, problema de internet")
        r1 = input("¿Podés ver la red WiFi en tu equipo? (Si/No): ")
        if r1 == "si":
            r2 = input("¿Te carga el google en el navegador? (Si/No): ")
            if r2 == "si":
                print("Tu internet funciona. El problema debe ser de un programa específico.")
            else:
                print("Hay conexión WiFi pero sin internet. Reiniciá el router.")
        else:
            print("No ves la red. Derivando a un técnico humano...")

    elif opcion == "2":
        print("Entendido, problema de hardware")
        r1 = input("¿El equipo prende? (Si/No): ").lower()
        if r1 == "no":
            print("Problema crítico. Derivando a técnico humano urgente.")
        else:
            r2 = input("¿El problema es con algún periférico? (teclado, mouse, pantalla) (si/no): ").lower()
            if r2 == "si":
                print("Probá desconectarlo y reconectarlo. Si persiste, lo reemplazamos.")
            else:
                if garantia == True:
                    print(f"Tu equipo {equipo} tiene garantía vigente.")
                    print("Iniciamos el proceso de reparación sin costo.")
                else:
                    print(f"Tu equipo {equipo} NO tiene garantía.")
                    print("La reparación puede tener costo. Un técnico te contactará con un presupuesto.")

    elif opcion == "3":
        print("Entendido, problema de software")
        r1 = input("¿El error es en un programa específico? (Si/No): ").lower()
        if r1 == "si":
            programa = input("¿Qué programa es? ")
            r2 = input(f"¿{programa} funcionaba bien antes? (si/no): ")
            if r2 == "si":
                print(f"Probá cerrar y reabrir {programa}. Si persiste, reiniciá el equipo.")
            else:
                print(f"Derivando para reinstalar {programa}.")
        else:
            r2 = input("¿Es un problema con Windows? (si/no): ")
            if r2 == "si":
                print("Derivando a técnico para revisión del sistema operativo.")
            else:
                print("Describí el problema y un técnico te contactará en breve.")

    elif opcion == "4":
        contador_ticket += 1
        print(f"\nMuchas Gracias por escribirnos {nombre}. Consulta registrada. ¡Que tengas una excelente jornada!")
        print(f"Tu número de ticket es: #{contador_ticket}")
        print("\nCerrando sesión...")
        input("\nPresioná Enter para salir...")
        exit()

    else:
        print("Opción no válida, intentá de nuevo")
