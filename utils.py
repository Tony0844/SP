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
fdp_f = None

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


def printear_variables_iniciales(tension_nominal, potencia_generada, rendimiento, fdp):
    phi_0 = desfase_inicial(fdp)
    p_0 = potencia_activa_consumida(potencia_generada, rendimiento)
    s_0 = potencia_aparente_consumida(p_0, fdp)
    q_0 = potencia_reactiva_consumida(s_0, phi_0)
    i_0 = corriente_consumida(s_0, tension_nominal)

    print(f"\t-Desfase inicial (φ₀): {f'{phi_0:.2f} rad' if phi_0 is not None else 'No disponible'}")
    print(f"\t-Potencia activa consumida (P₀): {f'{p_0:.2f} W' if p_0 is not None else 'No disponible'}")
    print(f"\t-Potencia aparente consumida (S₀): {f'{s_0:.2f} VA' if s_0 is not None else 'No disponible'}")
    print(f"\t-Potencia reactiva consumida (Q₀): {f'{q_0:.2f} VAR' if q_0 is not None else 'No disponible'}")
    print(f"\t-Corriente consumida (I₀): {f'{i_0:.2f} A' if i_0 is not None else 'No disponible'}")



# B) Instalacion con el FDP corregido:

def reactiva_condensador(q_0, q_f):
    try:
        return q_0 - q_f
    except TypeError:
        print("Los valores introducidos no son numéricos")
        return None


def capacidad_condensador_uF(q_c, frecuencia, tension_nominal):
    try:
        if frecuencia <= 0 or tension_nominal <= 0:
            print("La frecuencia y la tensión deben ser mayores que 0")
            return None
        c_faradios = q_c / (2 * math.pi * frecuencia * (tension_nominal ** 2))
        return c_faradios * 1e6  # Conversión a microfaradios 
    except ZeroDivisionError:
        print("La frecuencia o la tensión no pueden ser 0")
        return None
    except TypeError:
        print("Los valores introducidos no son numéricos")
        return None


def printear_variables_corregidas(tension_nominal, frecuencia_electrica, potencia_generada, rendimiento, fdp_0, fdp_f):
    
    phi_0 = desfase_inicial(fdp_0)
    p_0 = potencia_activa_consumida(potencia_generada, rendimiento)
    s_0 = potencia_aparente_consumida(p_0, fdp_0)
    q_0 = potencia_reactiva_consumida(s_0, phi_0)

    phi_f = desfase_inicial(fdp_f)
    p_f = p_0
    s_f = potencia_aparente_consumida(p_f, fdp_f)
    q_f = potencia_reactiva_consumida(s_f, phi_f)
    q_c = reactiva_condensador(q_0, q_f)
    c_uF = capacidad_condensador_uF(q_c, frecuencia_electrica, tension_nominal)
    i_f = corriente_consumida(s_f, tension_nominal)

    print(f"\t-Desfase final (φf): {f'{phi_f:.2f} rad' if phi_f is not None else 'No disponible'}")
    print(f"\t-Potencia reactiva condensador (Qc): {f'{q_c:.2f} VAR' if q_c is not None else 'No disponible'}")
    print(f"\t-Capacidad condensador (C): {f'{c_uF:.2f} µF' if c_uF is not None else 'No disponible'}")
    print(f"\t-Potencia activa final (Pf): {f'{p_f:.2f} W' if p_f is not None else 'No disponible'}")
    print(f"\t-Potencia aparente final (Sf): {f'{s_f:.2f} VA' if s_f is not None else 'No disponible'}")
    print(f"\t-Potencia reactiva final (Qf): {f'{q_f:.2f} VAR' if q_f is not None else 'No disponible'}")
    print(f"\t-Corriente final (If): {f'{i_f:.2f} A' if i_f is not None else 'No disponible'}")