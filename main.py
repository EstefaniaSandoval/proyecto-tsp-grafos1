from ciudades import ciudades
from distancias import matriz_distancias
from grafos import grafo_completo
from busqueda import exhaustiva
from heuristica import vecino_mas_cercano
from gap import gap_optimalidad
from utils import medir_tiempo
import pandas as pd

#Cantidad de ciudades a usar
n_ciudades = 6
lista_ciudades = list(ciudades.items())

ciudades_a_usar = dict(lista_ciudades[:n_ciudades])

print("Matriz de Distancias:")
matriz = matriz_distancias(ciudades_a_usar)
nombres = list(ciudades_a_usar.keys())
df = pd.DataFrame(matriz, index=nombres, columns=nombres)
print(df)

G = grafo_completo(ciudades_a_usar)

#Uso del algoritmo Búsqueda Exhaustiva
resultado_defE, tiempoE = medir_tiempo(exhaustiva, G, ciudades_a_usar, n_frames = 5)

longitudE = resultado_defE[0]
rutaE = resultado_defE[1]
ciclosE = resultado_defE[2]
animadorE = resultado_defE[3]

print("\nBúsqueda Exhaustiva:")
print(f"Mejor ruta: {rutaE}")
print(f"Longitud: {round(longitudE, 8)} Kilómetros")
print(f"Tiempo: {tiempoE}")
print(f"Ciclos: {ciclosE}")


#Uso del algoritmo Heurística Constructiva
resultado_defH, tiempoH = medir_tiempo(vecino_mas_cercano, G, ciudades_a_usar)

longitudH = resultado_defH[0]
rutaH = resultado_defH[1]
ciclosH = resultado_defH[2]
animadorH = resultado_defH[3]

print("\nHeurística Constructiva:")
print(f"Mejor ruta: {rutaH}")
print(f"Longitud: {round(longitudH, 8)} Kilómetros")
print(f"Tiempo: {tiempoH}")
print(f"Ciclos: {ciclosH}")


#Calcular gap optimalidad
g = gap_optimalidad(longitudH, longitudE)

print(f"\nGap de optimalidad: {round(g, 8)}%")