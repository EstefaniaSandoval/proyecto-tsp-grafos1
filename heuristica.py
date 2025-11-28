from utils import longitud_ciclo
from animadores_folium import AnimadorFoliumVecino

def vecino_mas_cercano(grafo, ciudades):
    #Crear el animador FOLIUM
    animador = AnimadorFoliumVecino(ciudades)

    #Obtener lista de nombres de ciudades
    nombres_ciudades = list(grafo.nodes)
    total_ciudades = len(nombres_ciudades)

    #Fijar la primera ciudad (Buenos Aires)
    ciudad_fija = nombres_ciudades[0]
    actual = ciudad_fija
    visitadas = {actual}
    ruta = [actual]

    contador_pasos = 0

    #Paso inicial (ciudad de inicio); Argentina en nuestro caso
    animador.agregar_paso(
        actual=actual, 
        siguiente=None, 
        visitadas=visitadas, 
        ruta_parcial=ruta, 
        distancia_paso=0, 
        razon="Ciudad de inicio"
    )
    
    while len(visitadas) < total_ciudades:
        contador_pasos += 1

        #Obtener vecinos
        vecinos = grafo[actual]
        no_visitadas = [ciudad for ciudad in vecinos if ciudad not in visitadas]

        #Elegir la ciudad más cercana
        if no_visitadas:
            menor_peso = vecinos[no_visitadas[0]]['peso']
            siguiente = no_visitadas[0]
            
            for ciudad in no_visitadas[1:]:
                peso_actual = vecinos[ciudad]['peso']
                if peso_actual < menor_peso:
                    menor_peso = peso_actual
                    siguiente = ciudad

            #Guardar este paso para la animación
            razon = f"Es la más cercana ({menor_peso:.2f} km)"
            animador.agregar_paso(
                actual=actual, 
                siguiente=siguiente, 
                visitadas=visitadas, 
                ruta_parcial=ruta, 
                distancia_paso=menor_peso, 
                razon=razon
            )
                        
            ruta.append(siguiente)
            visitadas.add(siguiente)
            actual = siguiente

    #Cerrar ciclo - regresar al inicio
    ruta.append(ciudad_fija)
    distancia_regreso = grafo[actual][ciudad_fija]['peso']
    
    animador.agregar_paso(
        actual=actual, 
        siguiente=ciudad_fija, 
        visitadas=visitadas, 
        ruta_parcial=ruta[:-1], 
        distancia_paso=distancia_regreso, 
        razon=f"Regreso al inicio ({distancia_regreso:.2f} km)"
    )

    #Calcular la longitud final
    longitud_minima = longitud_ciclo(ruta, grafo)
    ciclo_optimo = ruta

    #Establecer la ruta final en el animador
    animador.set_ruta_final(ciclo_optimo, longitud_minima)

    #PREPARAR ANIMACIÓN ANTES DE RETORNAR
    animador.preparar_animacion()

    return longitud_minima, ciclo_optimo, contador_pasos, animador