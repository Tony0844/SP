import utils
from time import sleep

# Limpiar consola al inicio
utils.limpiar_consola()

# Menu inicial
print("Datos")
print("-----")

while True:
    print("1. Tensión Nominal (Vₙ)")        
    print("2. Frecuencia Eléctrica (f)")
    print("3. Potencia generada (Pₘ)")       
    print("4. Rendimiento (η)")             
    print("5. Factor de potencia (FDP₀)\n")
    print("6. Comprobar valores")

    try:
        op = int(input("\nOpción: "))
    except ValueError:
        print("Opción no válida. Introduce un número.")
        sleep(1.5)
        utils.limpiar_consola()
        continue

    if op == 1:
        utils.tension_nominal = float(input("Tensión Nominal = "))
        print("Valor guardado")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 2:
        utils.frecuencia_electrica = float(input("Frecuencia Eléctrica = "))
        print("Valor guardado")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 3:
        utils.potencia_generada = float(input("Potencia generada = "))
        print("Valor guardado")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 4:
        utils.rendimiento = float(input("Rendimiento = "))
        print("Valor guardado")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 5:
        utils.fdp = float(input("Factor de Potencia = "))
        print("Valor guardado")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 6:
        utils.limpiar_consola()
        print("\nInstalación sin compensar")
        print("-------------------------")
        utils.printear_variables_iniciales(
            utils.tension_nominal,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp
        )
        input("\nPulsa Enter para continuar...")
        utils.limpiar_consola()

    # Comprobamos que se le ha asignado un valor a cada una de las variables
    if all(x is not None for x in (
        utils.tension_nominal,
        utils.frecuencia_electrica,
        utils.potencia_generada,
        utils.rendimiento,
        utils.fdp
    )):
        print("\nInstalación sin compensar")
        print("-------------------------")
        utils.printear_variables_iniciales(
            utils.tension_nominal,
            utils.frecuencia_electrica,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp
        )
        break