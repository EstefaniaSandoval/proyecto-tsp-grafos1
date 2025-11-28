from scipy.spatial.distance import euclidean

def calcular_peso(coordenadas1, coordenadas2):
    #Extraer coordenadas
    coord1 = [coordenadas1["latitud"], coordenadas1["longitud"]]
    coord2 = [coordenadas2["latitud"], coordenadas2["longitud"]]
    
    #Calcular distancia euclidiana
    distancia_grados = euclidean(coord1, coord2)

    grado_a_km = 111.32

    distancia_km = distancia_grados * grado_a_km
    
    return distancia_km

def matriz_distancias(ciudades):
    nombres = list(ciudades.keys())
    n = len(nombres)
    matriz = []
    
    for i in range(n):
        fila = []
        for j in range(n):
            if i == j:
                fila.append(0)  #Distancia de una ciudad a sí misma = 0
            else:
                #Calcular distancia entre ciudad i y ciudad j
                distancia = calcular_peso(ciudades[nombres[i]], ciudades[nombres[j]])
                fila.append(round(distancia, 2))

        matriz.append(fila)
    
    return matriz