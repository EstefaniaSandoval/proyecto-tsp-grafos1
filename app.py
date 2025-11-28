import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from ciudades import ciudades
from distancias import matriz_distancias
from grafos import grafo_completo
from busqueda import exhaustiva
from heuristica import vecino_mas_cercano
from visualizacion import dibujar_mapa_base, dibujar_ruta
from utils import medir_tiempo

#Configuración de la página
st.set_page_config(
    page_title="Problema del Viajante - TSP",
    layout="wide"
)

# Título principal
st.title("Problema del Viajante (TSP)")
st.markdown("### Comparación: Búsqueda Exhaustiva vs. Vecino Más Cercano")

# Sidebar para configuración
st.sidebar.header("Configuración")

# Selección de ciudades
n_ciudades = st.sidebar.slider(
    "Número de ciudades",
    min_value=6,
    max_value=min(9, len(ciudades)),
    value=6,
    help="Selecciona entre 6 y 9 ciudades"
)

# Obtener las ciudades seleccionadas
lista_ciudades = list(ciudades.items())
ciudades_a_usar = dict(lista_ciudades[:n_ciudades])

# Mostrar ciudades seleccionadas
st.sidebar.subheader("Ciudades seleccionadas")
for ciudad in ciudades_a_usar.keys():
    st.sidebar.text(f"• {ciudad}")

# Botón para ejecutar algoritmos
ejecutar = st.sidebar.button("▶Ejecutar Algoritmos", type="primary")

# Mostrar información de las ciudades
st.header("Ciudades y Coordenadas")

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Coordenadas Geográficas")
    df_coords = pd.DataFrame([
        {
            'Ciudad': ciudad,
            'Latitud': f"{info['latitud']:.4f}",
            'Longitud': f"{info['longitud']:.4f}"
        }
        for ciudad, info in ciudades_a_usar.items()
    ])
    st.dataframe(df_coords, use_container_width=True)

with col2:
    st.subheader("Matriz de Distancias (km)")
    matriz = matriz_distancias(ciudades_a_usar)
    nombres = list(ciudades_a_usar.keys())
    df_matriz = pd.DataFrame(matriz, index=nombres, columns=nombres)
    st.dataframe(df_matriz.style.format("{:.2f}"), use_container_width=True)

# Visualización del mapa base
st.header("Ubicación de las Ciudades")
fig_mapa, ax_mapa = plt.subplots(figsize=(12, 8))
dibujar_mapa_base(ciudades_a_usar, ax_mapa)
ax_mapa.set_title('Ciudades Seleccionadas', fontsize=14, fontweight='bold')
st.pyplot(fig_mapa)
plt.close()

# Ejecutar algoritmos cuando se presiona el botón
if ejecutar:
    st.header("Ejecutando Algoritmos...")
    
    # Crear el grafo
    G = grafo_completo(ciudades_a_usar)
    
    # Tabs para los resultados
    tab1, tab2, tab3 = st.tabs([
        "Búsqueda Exhaustiva",
        "Vecino Más Cercano",
        "Comparación"
    ])
    
    # ========== TAB 1: BÚSQUEDA EXHAUSTIVA ==========
    with tab1:
        st.subheader("Búsqueda Exhaustiva")
        
        with st.spinner("Evaluando todas las rutas posibles..."):
            resultado_E, tiempo_E = medir_tiempo(
                exhaustiva,
                G,
                ciudades_a_usar,
                n_frames=5
            )
            
            longitud_E = resultado_E[0]
            ruta_E = resultado_E[1]
            ciclos_E = resultado_E[2]
            animador_E = resultado_E[3]
        
        st.success("Búsqueda completada")
        
        # Métricas
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Longitud Óptima", f"{longitud_E:.2f} km")
        with col2:
            st.metric("Tiempo", tiempo_E)
        with col3:
            st.metric("Ciclos Evaluados", f"{ciclos_E:,}")
        
        # Ruta
        st.write("**Mejor ruta encontrada:**")
        st.code(" → ".join(ruta_E))
        
        # Visualización estática (mantenemos matplotlib para referencia)
        st.write("**Visualización de la ruta óptima:**")
        fig_E, ax_E = plt.subplots(figsize=(12, 8))
        dibujar_mapa_base(ciudades_a_usar, ax_E)
        dibujar_ruta(ciudades_a_usar, ruta_E, ax_E, color='blue', 
                    linewidth=3, label=f'Óptima: {longitud_E:.2f} km')
        ax_E.set_title('Solución Óptima - Búsqueda Exhaustiva', 
                      fontsize=14, fontweight='bold')
        ax_E.legend(loc='best')
        st.pyplot(fig_E)
        plt.close()
        
        # ANIMACIÓN FOLIUM AUTOMÁTICA
        st.write("**Animación del Proceso de Búsqueda:**")
        
        # Ejecutar automáticamente sin botón
        placeholder_anim_E = st.empty()
        
        with st.spinner("Iniciando animación automática..."):
            try:
                animador_E.animar_en_streamlit(placeholder_anim_E, intervalo=0.5)
                st.success("Animación completada")
            except Exception as e:
                st.error(f"Error en animación: {e}")
    
        # ========== TAB 2: VECINO MÁS CERCANO ==========
    with tab2:
        st.subheader("Vecino Más Cercano (Heurística)")
        
        with st.spinner("Construyendo ruta heurística..."):
            resultado_H, tiempo_H = medir_tiempo(
                vecino_mas_cercano,
                G,
                ciudades_a_usar
            )
            
            longitud_H = resultado_H[0]
            ruta_H = resultado_H[1]
            ciclos_H = resultado_H[2]
            animador_H = resultado_H[3]
        
        st.success("Construcción completada")
        
        # Métricas
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Longitud Heurística", f"{longitud_H:.2f} km")
        with col2:
            st.metric("Tiempo", tiempo_H)
        with col3:
            st.metric("Pasos", ciclos_H)
        
        # Ruta
        st.write("**Ruta encontrada:**")
        st.code(" → ".join(ruta_H))
        
        # Visualización estática
        st.write("**Visualización de la ruta heurística:**")
        fig_H, ax_H = plt.subplots(figsize=(12, 8))
        dibujar_mapa_base(ciudades_a_usar, ax_H)
        dibujar_ruta(ciudades_a_usar, ruta_H, ax_H, color='green',
                    linewidth=3, label=f'Heurística: {longitud_H:.2f} km')
        ax_H.set_title('Solución Heurística - Vecino Más Cercano',
                      fontsize=14, fontweight='bold')
        ax_H.legend(loc='best')
        st.pyplot(fig_H)
        plt.close()
        
        # ANIMACIÓN FOLIUM AUTOMÁTICA (IGUAL QUE EXHAUSTIVA)
        st.write("**Animación del Proceso de Construcción:**")
        
        # Ejecutar automáticamente sin botón
        placeholder_anim_H = st.empty()
        
        with st.spinner("Iniciando animación automática..."):
            try:
                animador_H.animar_en_streamlit(placeholder_anim_H, intervalo=0.8)
                st.success("Animación completada")
            except Exception as e:
                st.error(f"Error en animación: {e}")
    
    # ========== TAB 3: COMPARACIÓN ==========
    with tab3:
        st.subheader("Análisis Comparativo")
        
        # Calcular gap
        gap = ((longitud_H - longitud_E) / longitud_E) * 100
        
        # Métricas comparativas
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(
                "Gap de Optimalidad",
                f"{gap:.2f}%",
                delta=f"{longitud_H - longitud_E:.2f} km",
                delta_color="inverse"
            )
        with col2:
            st.metric(
                "Diferencia en Evaluaciones",
                f"{ciclos_E / ciclos_H:.1f}x",
                help="Cuántas veces más evaluaciones hace la búsqueda exhaustiva"
            )
        with col3:
            if gap == 0:
                st.success("¡Misma solución!")
            elif gap < 5:
                st.success("Gap < 5%: Excelente")
            elif gap < 15:
                st.warning("Gap < 15%: Aceptable")
            else:
                st.error("Gap significativo")
        
        # Tabla comparativa
        st.write("**Tabla Comparativa:**")
        df_comparacion = pd.DataFrame({
            'Algoritmo': ['Búsqueda Exhaustiva', 'Vecino Más Cercano'],
            'Longitud (km)': [f"{longitud_E:.2f}", f"{longitud_H:.2f}"],
            'Tiempo': [tiempo_E, tiempo_H],
            'Evaluaciones': [f"{ciclos_E:,}", ciclos_H],
            'Gap (%)': ['-', f"{gap:.2f}"]
        })
        df_comparacion = df_comparacion.astype(str)
        st.dataframe(df_comparacion, use_container_width=True)
        
        # Visualización lado a lado (mantenemos matplotlib)
        st.write("**Comparación Visual:**")
        fig_comp, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 8))
        
        # Exhaustiva
        dibujar_mapa_base(ciudades_a_usar, ax1)
        dibujar_ruta(ciudades_a_usar, ruta_E, ax1, color='blue',
                    linewidth=3, label=f'Óptima: {longitud_E:.2f} km')
        ax1.set_title('Búsqueda Exhaustiva', fontsize=14, fontweight='bold')
        ax1.legend(loc='best')
        
        # Heurística
        dibujar_mapa_base(ciudades_a_usar, ax2)
        dibujar_ruta(ciudades_a_usar, ruta_H, ax2, color='green',
                    linewidth=3, label=f'Heurística: {longitud_H:.2f} km')
        ax2.set_title('Vecino Más Cercano', fontsize=14, fontweight='bold')
        ax2.legend(loc='best')
        
        plt.tight_layout()
        st.pyplot(fig_comp)
        plt.close()
        
        # Análisis
        st.write("**Análisis:**")
        if gap == 0:
            st.info("Ambos métodos encontraron la misma ruta óptima. "
                   "En este caso, la heurística fue perfecta.")
        elif gap < 5:
            st.info(f"La solución heurística es excelente, solo {gap:.2f}% "
                   f"más larga que el óptimo. El ahorro de tiempo puede "
                   f"justificar el uso de la heurística.")
        elif gap < 15:
            st.warning(f"La solución heurística es aceptable ({gap:.2f}% "
                      f"sobre el óptimo), pero hay margen de mejora.")
        else:
            st.error(f"La solución heurística es significativamente peor "
                    f"({gap:.2f}% sobre el óptimo). Para este caso podría "
                    f"valer la pena usar búsqueda exhaustiva.")

# Información adicional
st.sidebar.markdown("---")
st.sidebar.info(
    "**Instrucciones:**\n\n"
    "1. Selecciona el número de ciudades\n"
    "2. Presiona 'Ejecutar Algoritmos'\n"
    "3. Revisa los resultados en las pestañas\n"
    "4. Usa los botones 'Iniciar Animación' para ver los procesos en mapas reales"
)

st.sidebar.markdown("---")
st.sidebar.caption("Proyecto de Teoría de Grafos")