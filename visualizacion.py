import matplotlib.pyplot as plt

def preparar_coordenadas(ciudades):
    """Extrae las coordenadas para graficar"""
    nombres = list(ciudades.keys())
    lats = [ciudades[c]["latitud"] for c in nombres]
    lons = [ciudades[c]["longitud"] for c in nombres]
    return nombres, lats, lons

def dibujar_mapa_base(ciudades, ax=None):
    """Dibuja el mapa base con las ciudades"""
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 10))
    
    nombres, lats, lons = preparar_coordenadas(ciudades)
    
    # Dibujar ciudades
    ax.scatter(lons, lats, c='red', s=200, zorder=5, edgecolors='black', linewidth=2)
    
    # Etiquetar ciudades
    for nombre, lat, lon in zip(nombres, lats, lons):
        ax.annotate(nombre, (lon, lat), xytext=(5, 5), 
                   textcoords='offset points', fontsize=9, 
                   fontweight='bold', bbox=dict(boxstyle='round,pad=0.3', 
                   facecolor='yellow', alpha=0.7))
    
    ax.set_xlabel('Longitud', fontsize=12)
    ax.set_ylabel('Latitud', fontsize=12)
    ax.grid(True, alpha=0.3)
    
    return ax

def dibujar_ruta(ciudades, ruta, ax=None, color='blue', linewidth=2, alpha=0.6, label=None):
    """Dibuja una ruta completa en el mapa"""
    if ax is None:
        fig, ax = plt.subplots(figsize=(12, 10))
        dibujar_mapa_base(ciudades, ax)
    
    # Obtener coordenadas de la ruta
    lats = [ciudades[ciudad]["latitud"] for ciudad in ruta]
    lons = [ciudades[ciudad]["longitud"] for ciudad in ruta]
    
    # Dibujar la ruta
    ax.plot(lons, lats, color=color, linewidth=linewidth, 
            alpha=alpha, marker='o', markersize=8, label=label)
    
    # Marcar inicio/fin
    ax.scatter(lons[0], lats[0], c='green', s=300, zorder=6, 
              edgecolors='black', linewidth=2, marker='*', label='Inicio/Fin')
    
    if label:
        ax.legend(loc='best')
    
    return ax