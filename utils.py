import time

def medir_tiempo(f, *args, **kwargs):
    """
    Mide el tiempo de ejecución de una función
    
    Parámetros:
    - f: función a ejecutar
    - *args: argumentos posicionales para la función
    - **kwargs: argumentos con nombre para la función
    """
    inicio = time.time()
    resultado_def = f(*args, **kwargs)
    fin = time.time()
    tiempo = fin - inicio

    # Pasar a minutos y segundos; Esto, para evaluar cálculos más grandes
    minutos = int(tiempo // 60)
    segundos = tiempo % 60

    palabra_min = "minuto" if minutos == 1 else "minutos"
    palabra_seg = "segundo" if round(segundos, 2) == 1 else "segundos"

    texto = f"{minutos} {palabra_min} y {segundos:.8f} {palabra_seg}"

    return resultado_def, texto

def longitud_ciclo(ciclo, grafo):
    distancia_total = 0

    for ciudad in range(len(ciclo) - 1):
        distancia_total += grafo[ciclo[ciudad]][ciclo[ciudad+1]]['peso']

    return distancia_total