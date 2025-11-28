import networkx as nx
from distancias import calcular_peso

def grafo_completo(ciudades):
    #Crear grafo completo
    G = nx.complete_graph(ciudades.keys())

    #Asignar pesos (distancias) a cada arista
    for ciudad1 in ciudades:
        for ciudad2 in ciudades:
            if ciudad1 != ciudad2:
                distancia = calcular_peso(ciudades[ciudad1], ciudades[ciudad2])
                G[ciudad1][ciudad2]['peso'] = distancia

    return G
