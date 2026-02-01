# -*- coding: utf-8 -*-
"""
Editor de Spyder

Este es un archivo temporal.
"""

import re

def dd_to_dms(decimal):
    """Convierte grados decimales a (grados, minutos, segundos)."""
    signo = "-" if decimal < 0 else ""
    decimal_abs = abs(decimal)
    grados = int(decimal_abs)
    resto_minutos = (decimal_abs - grados) * 60
    minutos = int(resto_minutos)
    segundos = (resto_minutos - minutos) * 60
    return f"{signo}{grados}° {minutos}' {segundos:.2f}\""

def dms_to_dd(texto_dms):
    """Extrae números de una cadena y los convierte a decimal."""
    # Extraemos todos los números (incluyendo decimales) del texto
    numeros = re.findall(r"[-+]?\d*\.\d+|\d+", texto_dms)
    
    if len(numeros) < 3:
        raise ValueError("Se necesitan al menos 3 números (Grados, Minutos, Segundos).")
    
    g, m, s = map(float, numeros[:3])
    
    # Calculamos el valor decimal
    decimal = abs(g) + (m / 60) + (s / 3600)
    
    # Si el texto contiene Sur (S) u Oeste (W/O) o el grado es negativo, invertimos signo
    es_negativo = any(c in texto_dms.upper() for c in ['S', 'W', 'O']) or g < 0
    return -decimal if es_negativo else decimal

# --- Programa Principal ---
print("= CONVERSOR DE COORDENADAS GEOGRÁFICAS =")
print("1. Grados Decimales (DD) -> Grados, Minutos y Segundos (DMS)")
print("2. Grados, Minutos y Segundos (DMS) -> Grados Decimales (DD)")

opcion = input("\nSeleccione una opción (1 o 2): ")

try:
    if opcion == "1":
        valor = float(input("Ingrese los grados decimales (ej. -34.6037): "))
        print(f"\nResultado DMS: {dd_to_dms(valor)}")
        
    elif opcion == "2":
        print("\nPuede ingresar solo números o la cadena completa (ej. 14° 15' 12.96'' N)")
        valor = input("Ingrese la coordenada DMS: ")
        resultado = dms_to_dd(valor)
        print(f"\nResultado Decimal: {resultado:.6f}°")
    else:
        print("Opción no válida.")

except ValueError as e:
    print(f"\nError de entrada: {e}")
    print("Asegúrese de usar puntos para decimales y no letras innecesarias.")

