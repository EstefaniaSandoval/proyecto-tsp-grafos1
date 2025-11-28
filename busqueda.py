from utils import longitud_ciclo
from itertools import permutations
from math import factorial
from animadores_folium import AnimadorFoliumExhaustiva

def exhaustiva(grafo, ciudades, n_frames=5):
    #Crear el animador FOLIUM
    animador = AnimadorFoliumExhaustiva(ciudades)

    #Obtener lista de nombres de ciudades
    nombres_ciudades = list(grafo.nodes)

    #Fijar la primera ciudad (Buenos Aires)
    ciudad_fija = nombres_ciudades[0]

    #Las demás ciudades para permutar
    resto_ciudades = nombres_ciudades[1:]

    #Generar todas las permutaciones de forma sistemática
    ciclo_hamiltoniano = permutations(resto_ciudades)

    longitud_inicial = None
    ruta_inicial = None

    n = len(resto_ciudades)
    total_permutaciones = factorial(n)
    mitad = total_permutaciones // 2

    contador_ciclos = 0

    #Calcular intervalo para frames
    intervalo_frames = max(1, total_permutaciones // n_frames)

    #Ciclo óptimo y longitud mínima
    for ciudad in ciclo_hamiltoniano:
        #Solo los ciclos únicos
        if contador_ciclos == mitad:
            break

        ciclo = [ciudad_fija] + list(ciudad) + [ciudad_fija]
        longitud = longitud_ciclo(ciclo, grafo)

        #Agregar evaluación
        if contador_ciclos % intervalo_frames == 0:
            animador.agregar_evaluacion(ciclo, longitud)

        #Comparar longitudes
        if longitud_inicial is None or longitud < longitud_inicial:
            longitud_inicial = longitud
            ruta_inicial = ciclo

            #Siempre guardar cuando encontramos una mejora
            animador.agregar_evaluacion(ciclo, longitud)

        contador_ciclos += 1

    ciclo_optimo = ruta_inicial
    longitud_minima = longitud_inicial

    #Prepara la animación
    animador.preparar_animacion(n_frames=min(20, contador_ciclos))

    return longitud_minima, ciclo_optimo, contador_ciclos, animador