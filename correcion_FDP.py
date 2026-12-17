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
    print("5. Factor de potencia inicial (FDP₀)")
    print("6. Factor de potencia final (FDPf)\n")
    print("7. Comprobar valores")

    try:
        op = int(input("\nOpción: "))
    except ValueError:
        print("Opción no válida. Introduce un número.")
        sleep(1.5)
        utils.limpiar_consola()
        continue

    if op == 1:
        try:
            utils.tension_nominal = float(input("Tensión Nominal (V) = "))
            print("Valor guardado")
        except ValueError:
            print("Introduce un número válido.")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 2:
        try:
            utils.frecuencia_electrica = float(input("Frecuencia Eléctrica (Hz) = "))
            print("Valor guardado")
        except ValueError:
            print("Introduce un número válido.")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 3:
        try:
            utils.potencia_generada = float(input("Potencia generada (W) = "))
            print("Valor guardado")
        except ValueError:
            print("Introduce un número válido.")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 4:
        try:
            utils.rendimiento = float(input("Rendimiento (0 a 1) = "))
            print("Valor guardado")
        except ValueError:
            print("Introduce un número válido.")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 5:
        try:
            utils.fdp = float(input("Factor de Potencia inicial (FDP₀) = "))
            print("Valor guardado")
        except ValueError:
            print("Introduce un número válido.")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 6:
        try:
            utils.fdp_f = float(input("Factor de Potencia final (FDPf) = "))
            print("Valor guardado")
        except ValueError:
            print("Introduce un número válido.")
        sleep(1.5)
        utils.limpiar_consola()

    elif op == 7:
        utils.limpiar_consola()
        if any(x is None for x in (
            utils.tension_nominal,
            utils.frecuencia_electrica,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp,
            utils.fdp_f
        )):
            print("\nFaltan datos por introducir:")
            print(f"  - Tensión Nominal: {utils.tension_nominal}")
            print(f"  - Frecuencia Eléctrica: {utils.frecuencia_electrica}")
            print(f"  - Potencia generada: {utils.potencia_generada}")
            print(f"  - Rendimiento: {utils.rendimiento}")
            print(f"  - Factor de potencia inicial (FDP₀): {utils.fdp}")
            print(f"  - Factor de potencia final (FDPf): {utils.fdp_f}")
        else:
            print("\nInstalación sin compensar")
            print("---------------------------")
            utils.printear_variables_iniciales(
                utils.tension_nominal,
                utils.potencia_generada,
                utils.rendimiento,
                utils.fdp
            )
            print("\nInstalación con el FDP corregido")
            print("--------------------------------")
            utils.printear_variables_corregidas(
                utils.tension_nominal,
                utils.frecuencia_electrica,
                utils.potencia_generada,
                utils.rendimiento,
                utils.fdp,
                utils.fdp_f
            )
        input("\nPulsa Enter para continuar...")
        utils.limpiar_consola()

    # Comprobamos que se le ha asignado un valor a cada una de las variables
    if all(x is not None for x in (
        utils.tension_nominal,
        utils.frecuencia_electrica,
        utils.potencia_generada,
        utils.rendimiento,
        utils.fdp,
        utils.fdp_f
    )):
        utils.limpiar_consola()
        print("\nInstalación sin compensar")
        print("-------------------------")
        utils.printear_variables_iniciales(
            utils.tension_nominal,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp
        )
        print("\nInstalación con el FDP corregido")
        print("--------------------------------")
        utils.printear_variables_corregidas(
            utils.tension_nominal,
            utils.frecuencia_electrica,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp,
            utils.fdp_f
        )
        break
    # Comprobamos que se le ha asignado un valor a cada una de las variables
    if all(x is not None for x in (
        utils.tension_nominal,
        utils.frecuencia_electrica,
        utils.potencia_generada,
        utils.rendimiento,
        utils.fdp,
        utils.fdp_f
    )):
        utils.limpiar_consola()
        print("\nInstalación sin compensar")
        print("-------------------------")
        utils.printear_variables_iniciales(
            utils.tension_nominal,
            utils.frecuencia_electrica,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp
        )
        print("\nInstalación con el FDP corregido")
        print("--------------------------------")
        utils.printear_variables_corregidas(
            utils.tension_nominal,
            utils.frecuencia_electrica,
            utils.potencia_generada,
            utils.rendimiento,
            utils.fdp,
            utils.fdp_f
        )
        break