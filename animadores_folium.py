import folium
from streamlit_folium import folium_static
import time

class AnimadorFoliumExhaustiva:
    """Clase para animar la búsqueda exhaustiva en mapas Folium"""
    
    def __init__(self, ciudades):
        self.ciudades = ciudades
        self.historial_rutas = []
        self.historial_longitudes = []
        self.mejor_ruta = None
        self.mejor_longitud = float('inf')
        self.frames = []  # Aquí guardaremos los mapas Folium
    
    def agregar_evaluacion(self, ruta, longitud):
        """Agrega una evaluación al historial"""
        if len(ruta) < 2:
            return
        
        self.historial_rutas.append(ruta.copy())
        self.historial_longitudes.append(longitud)
        
        if longitud < self.mejor_longitud:
            self.mejor_longitud = longitud
            self.mejor_ruta = ruta.copy()
    
    def crear_mapa_frame(self, ruta_actual, longitud_actual, evaluacion_actual, total_evaluaciones):
        """Crea un frame (mapa Folium) para la animación"""
        
        #Calcular centro del mapa
        lats = [info['latitud'] for info in self.ciudades.values()]
        lons = [info['longitud'] for info in self.ciudades.values()]
        centro_lat = sum(lats) / len(lats)
        centro_lon = sum(lons) / len(lons)
        
        #Crear mapa base
        mapa = folium.Map(
            location=[centro_lat, centro_lon],
            zoom_start=5,
            tiles='OpenStreetMap',
            width='100%',
            height='500px'
        )
        
        #Agregar ciudades
        for ciudad, info in self.ciudades.items():
            folium.Marker(
                [info['latitud'], info['longitud']],
                popup=f"<b>{ciudad}</b>",
                tooltip=ciudad,
                icon=folium.Icon(color='red', icon='city', prefix='fa')
            ).add_to(mapa)
        
        #Dibujar ruta
        if len(ruta_actual) > 1:
            coords_actual = [
                [self.ciudades[ciudad]['latitud'], self.ciudades[ciudad]['longitud']]
                for ciudad in ruta_actual
            ]
            
            folium.PolyLine(
                coords_actual,
                color='orange',
                weight=4,
                opacity=0.7,
                popup=f"Ruta evaluando: {longitud_actual:.2f} km",
                tooltip="Ruta en evaluación"
            ).add_to(mapa)
        
        #Mostrar mejor ruta
        if self.mejor_ruta and len(self.mejor_ruta) > 1:
            coords_mejor = [
                [self.ciudades[ciudad]['latitud'], self.ciudades[ciudad]['longitud']]
                for ciudad in self.mejor_ruta
            ]
            
            folium.PolyLine(
                coords_mejor,
                color='green',
                weight=6,
                opacity=0.9,
                popup=f"Mejor ruta: {self.mejor_longitud:.2f} km",
                tooltip="Mejor ruta encontrada hasta ahora"
            ).add_to(mapa)
        
        # AGREGAR INFORMACIÓN
        title_html = f'''
            <h3 align="center" style="font-size:16px">
            Búsqueda Exhaustiva - Evaluación {evaluacion_actual}/{total_evaluaciones}
            </h3>
            <p align="center">
            Evaluando: {longitud_actual:.2f} km | <span style="color:green; font-weight:bold">Mejor: {self.mejor_longitud:.2f} km</span>
            </p>
        '''
        
        mapa.get_root().html.add_child(folium.Element(title_html))
        
        return mapa
    
    def preparar_animacion(self, n_frames=20):
        """Prepara todos los frames para la animación"""
        total_rutas = len(self.historial_rutas)
        
        if total_rutas == 0:
            #Frame por defecto si no hay historial
            mapa_default = self.crear_mapa_frame([], 0, 0, 0)
            self.frames = [mapa_default]
            return
        
        #Seleccionar frames distribuidos
        indices = []
        if total_rutas <= n_frames:
            indices = range(total_rutas)
        else:
            step = total_rutas // n_frames
            indices = range(0, total_rutas, step)
            # Asegurar que el último frame esté incluido
            if indices[-1] != total_rutas - 1:
                indices = list(indices) + [total_rutas - 1]
        
        #Crear frames
        self.frames = []
        for idx in indices:
            if idx < len(self.historial_rutas):
                ruta = self.historial_rutas[idx]
                longitud = self.historial_longitudes[idx]
                frame = self.crear_mapa_frame(ruta, longitud, idx + 1, total_rutas)
                self.frames.append(frame)
    
    def animar_en_streamlit(self, placeholder, intervalo=0.5):
        """Ejecuta la animación en Streamlit automáticamente"""
        if not self.frames:
            return
        
        #Reproducir todos los frames
        for frame in self.frames:
            with placeholder:
                folium_static(frame, width=1200, height=550)
            time.sleep(intervalo)


class AnimadorFoliumVecino:
    """Clase para animar el vecino más cercano en mapas Folium"""
    
    def __init__(self, ciudades):
        self.ciudades = ciudades
        self.pasos = []  #Guarda información de cada paso
        self.frames = [] #Mapas Folium para cada paso
    
    def agregar_paso(self, actual, siguiente, visitadas, ruta_parcial, distancia_paso, razon):
        """Agrega un paso del algoritmo"""
        self.pasos.append({
            'actual': actual,
            'siguiente': siguiente,
            'visitadas': visitadas.copy(),
            'ruta_parcial': ruta_parcial.copy(),
            'distancia_paso': distancia_paso,
            'razon': razon
        })
    
    def crear_mapa_frame(self, paso, numero_paso):
        """Crea un frame para un paso específico"""
        
        #Calcular centro del mapa
        lats = [info['latitud'] for info in self.ciudades.values()]
        lons = [info['longitud'] for info in self.ciudades.values()]
        centro_lat = sum(lats) / len(lats)
        centro_lon = sum(lons) / len(lons)
        
        mapa = folium.Map(
            location=[centro_lat, centro_lon],
            zoom_start=6,
            tiles='OpenStreetMap'
        )
        
        #Colores para los estados
        for ciudad, info in self.ciudades.items():
            #Determinar color según estado
            if ciudad == paso['actual']:
                color = 'orange'
                icono = 'star'
            elif ciudad == paso['siguiente']:
                color = 'green'
                icono = 'play'
            elif ciudad in paso['visitadas']:
                color = 'gray'
                icono = 'check'
            else:
                color = 'red'
                icono = 'city'
            
            folium.Marker(
                [info['latitud'], info['longitud']],
                popup=f"<b>{ciudad}</b>",
                tooltip=ciudad,
                icon=folium.Icon(color=color, icon=icono, prefix='fa')
            ).add_to(mapa)
        
        #Ruta parcial
        if len(paso['ruta_parcial']) > 1:
            coords_ruta = [
                [self.ciudades[ciudad]['latitud'], self.ciudades[ciudad]['longitud']]
                for ciudad in paso['ruta_parcial']
            ]
            
            folium.PolyLine(
                coords_ruta,
                color='blue',
                weight=4,
                opacity=0.7,
                popup="Ruta construida",
                tooltip="Ruta parcial"
            ).add_to(mapa)
        
        #Dibujar flecha entre actúal y el siguiente
        if paso['siguiente']:
            coords_flecha = [
                [self.ciudades[paso['actual']]['latitud'], self.ciudades[paso['actual']]['longitud']],
                [self.ciudades[paso['siguiente']]['latitud'], self.ciudades[paso['siguiente']]['longitud']]
            ]
            
            folium.PolyLine(
                coords_flecha,
                color='red',
                weight=6,
                opacity=0.9,
                popup=f"Próximo movimiento: {paso['distancia_paso']:.2f} km",
                tooltip="Siguiente paso"
            ).add_to(mapa)
        
        info_text = f"""
            <h4 align="center">Vecino Más Cercano - Paso {numero_paso}</h4>
            <p><b>Actual:</b> {paso['actual']}</p>
            <p><b>Siguiente:</b> {paso['siguiente'] or 'Regresando al inicio'}</p>
            <p><b>Distancia:</b> {paso['distancia_paso']:.2f} km</p>
            <p><b>Razón:</b> {paso['razon']}</p>
        """
        
        mapa.get_root().html.add_child(folium.Element(info_text))
        
        return mapa
    
    def preparar_animacion(self):
        """Prepara todos los frames de la animación"""
        self.frames = []
        
        for i, paso in enumerate(self.pasos):
            frame = self.crear_mapa_frame(paso, i + 1)
            self.frames.append(frame)
    
    def animar_en_streamlit(self, placeholder, intervalo=1.0):
        """Ejecuta la animación en Streamlit"""
        if not self.frames:
            self.preparar_animacion()
        
        for frame in self.frames:
            with placeholder:
                folium_static(frame, width=800, height=500)
            time.sleep(intervalo)

class AnimadorFoliumVecino:
    """Clase para animar el vecino más cercano en mapas Folium"""
    
    def __init__(self, ciudades):
        self.ciudades = ciudades
        self.pasos = []  # Guarda información de cada paso
        self.frames = [] # Mapas Folium para cada paso
        self.ruta_final = None
        self.longitud_final = None
    
    def agregar_paso(self, actual, siguiente, visitadas, ruta_parcial, distancia_paso, razon):
        """Agrega un paso del algoritmo"""
        self.pasos.append({
            'actual': actual,
            'siguiente': siguiente,
            'visitadas': visitadas.copy(),
            'ruta_parcial': ruta_parcial.copy(),
            'distancia_paso': distancia_paso,
            'razon': razon
        })
    
    def set_ruta_final(self, ruta_final, longitud_final):
        """Establece la ruta final completa"""
        self.ruta_final = ruta_final
        self.longitud_final = longitud_final
    
    def crear_mapa_frame(self, paso, numero_paso, total_pasos):
        """Crea un frame para un paso específico"""
        
        #Calcular centro del mapa
        lats = [info['latitud'] for info in self.ciudades.values()]
        lons = [info['longitud'] for info in self.ciudades.values()]
        centro_lat = sum(lats) / len(lats)
        centro_lon = sum(lons) / len(lons)
        
        mapa = folium.Map(
            location=[centro_lat, centro_lon],
            zoom_start=5,
            tiles='OpenStreetMap',
            width='100%',
            height='500px'
        )
        
        #Colores para los estados
        for ciudad, info in self.ciudades.items():
            #Determinar color según estado
            if ciudad == paso['actual']:
                color = 'orange'
                icono = 'star'
                etiqueta = f"Actual: {ciudad}"
            elif ciudad == paso['siguiente']:
                color = 'green'
                icono = 'play'
                etiqueta = f"Siguiente: {ciudad}"
            elif ciudad in paso['visitadas']:
                color = 'gray'
                icono = 'check'
                etiqueta = f"Visitada: {ciudad}"
            else:
                color = 'red'
                icono = 'city'
                etiqueta = f"Por visitar: {ciudad}"
            
            folium.Marker(
                [info['latitud'], info['longitud']],
                popup=f"<b>{ciudad}</b><br>{etiqueta}",
                tooltip=etiqueta,
                icon=folium.Icon(color=color, icon=icono, prefix='fa')
            ).add_to(mapa)
        
        #Ruta parcial
        if len(paso['ruta_parcial']) > 1:
            coords_ruta = [
                [self.ciudades[ciudad]['latitud'], self.ciudades[ciudad]['longitud']]
                for ciudad in paso['ruta_parcial']
            ]
            
            folium.PolyLine(
                coords_ruta,
                color='blue',
                weight=4,
                opacity=0.7,
                popup=f"Ruta parcial ({len(paso['ruta_parcial'])} ciudades)",
                tooltip="Ruta construida hasta ahora"
            ).add_to(mapa)
        
        #Dibuja flecha entre el actúal y el siguientee
        if paso['siguiente']:
            coords_flecha = [
                [self.ciudades[paso['actual']]['latitud'], self.ciudades[paso['actual']]['longitud']],
                [self.ciudades[paso['siguiente']]['latitud'], self.ciudades[paso['siguiente']]['longitud']]
            ]
            
            folium.PolyLine(
                coords_flecha,
                color='red',
                weight=6,
                opacity=0.9,
                dash_array='5, 10',
                popup=f"Próximo movimiento: {paso['distancia_paso']:.2f} km",
                tooltip=f"→ {paso['siguiente']} ({paso['distancia_paso']:.2f} km)"
            ).add_to(mapa)
        
        #Ruta final
        es_ultimo_paso = (numero_paso == total_pasos)
        if es_ultimo_paso and self.ruta_final and len(self.ruta_final) > 1:
            coords_final = [
                [self.ciudades[ciudad]['latitud'], self.ciudades[ciudad]['longitud']]
                for ciudad in self.ruta_final
            ]
            
            folium.PolyLine(
                coords_final,
                color='green',
                weight=6,
                opacity=0.9,
                popup=f"RUTA FINAL: {self.longitud_final:.2f} km",
                tooltip="Ruta completa"
            ).add_to(mapa)
        
        if es_ultimo_paso:
            title_html = f'''
                <h3 align="center" style="font-size:16px; background-color:green; color:white; padding:10px">
                CONSTRUCCIÓN COMPLETADA - Ruta Final: {self.longitud_final:.2f} km
                </h3>
            '''
        else:
            title_html = f'''
                <h3 align="center" style="font-size:16px">
                Vecino Más Cercano - Paso {numero_paso}/{total_pasos}
                </h3>
                <p align="center">
                <b>Actual:</b> {paso['actual']} | <b>Siguiente:</b> {paso['siguiente'] or 'Regresando'} | 
                <b>Distancia:</b> {paso['distancia_paso']:.2f} km
                </p>
                <p align="center" style="font-size:12px">
                <b>Razón:</b> {paso['razon']}
                </p>
            '''
        
        mapa.get_root().html.add_child(folium.Element(title_html))
        
        return mapa
    
    def preparar_animacion(self):
        """Prepara todos los frames de la animación"""
        self.frames = []
        total_pasos = len(self.pasos)
        
        for i, paso in enumerate(self.pasos):
            frame = self.crear_mapa_frame(paso, i + 1, total_pasos)
            self.frames.append(frame)
    
    def animar_en_streamlit(self, placeholder, intervalo=0.8):
        """Ejecuta la animación en Streamlit automáticamente"""
        if not self.frames:
            self.preparar_animacion()
        
        # Reproducir todos los frames
        for frame in self.frames:
            with placeholder:
                folium_static(frame, width=1200, height=550)
            time.sleep(intervalo)