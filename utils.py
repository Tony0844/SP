import os
import subprocess
import math

# Limpiar la consola
def limpiar_consola():
    comando = "cls" if os.name == "nt" else "clear"
    subprocess.run(comando, shell=True)


# Valor de las variables iniciales
tension_nominal = None
frecuencia_electrica = None
potencia_generada = None
rendimiento = None
fdp = None


# A) En la instalacion sin compensar:
def desfase_inicial(fdp):
    try:    
        if fdp <= 0 or fdp > 1: # Comprobamos que el FDP este entre 0-1
            print("El factor de potencia debe estar entre 0 y 1 (sin incluir 0)")
            return None
        return math.acos(fdp)
    except TypeError:
        print("El valor introducido no es numérico")
        return None


def potencia_activa_consumida(potencia_generada, rendimiento):
    try:
        if rendimiento <= 0 or rendimiento > 1:
            print("El rendimiento debe estar entre 0 y 1 (sin incluir 0)")
            return None
        return potencia_generada / rendimiento
    except ZeroDivisionError:
        print("El rendimiento no puede ser 0")
        return None
    except TypeError:
        print("Los valores introducidos no son numéricos")
        return None


def potencia_aparente_consumida(potencia_activa, fdp):
    try:
        return potencia_activa / fdp
    except ZeroDivisionError:
        print("El factor de potencia no puede ser 0")
        return None
    except TypeError:
        print("Los valores introducidos no son numéricos")
        return None


def potencia_reactiva_consumida(potencia_aparente, phi_0):
    try:
        return potencia_aparente * math.sin(phi_0)
    except TypeError:
        print("Los valores introducidos no son numéricos")
        return None


def corriente_consumida(potencia_aparente, tension_nominal):
    try:
        if tension_nominal < 0:
            print("La tensión nominal no puede ser negativa")
            return None
        return potencia_aparente / tension_nominal
    except ZeroDivisionError:
        print("La tensión nominal no puede ser 0")
        return None
    except TypeError:
        print("Los valores introducidos no son numéricos")
        return None


def printear_variables_iniciales(tension_nominal, frecuencia_electrica, potencia_generada, rendimiento, fdp):
    phi_0 = desfase_inicial(fdp)
    p_0 = potencia_activa_consumida(potencia_generada, rendimiento)
    s_0 = potencia_aparente_consumida(p_0, fdp)
    q_0 = potencia_reactiva_consumida(s_0, phi_0)
    i_0 = corriente_consumida(s_0, tension_nominal)

    print(f"\t-Desfase inicial (φ₀): {phi_0}")
    print(f"\t-Potencia activa consumida (P₀): {p_0}")
    print(f"\t-Potencia aparente consumida (S₀): {s_0}")
    print(f"\t-Potencia reactiva consumida (Q₀): {q_0}")
    print(f"\t-Corriente consumida (I₀): {i_0}")