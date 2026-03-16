import pandas as pd
import plotly.graph_objects as go  # Importación de plotly.graph_objects como go
import streamlit as st

st.header('Gráficos Venta de coches')


car_data = pd.read_csv('vehicles_us.csv')


hist_check = st.checkbox('Construir histograma')
scat_check = st.checkbox('Construir dispersión')

# Lógica a ejecutar cuando se hace clic en el botón
if hist_check:
    # Escribir un mensaje en la aplicación
    st.write(
        'Creación de un histograma para el conjunto de datos de anuncios de venta de coches')

    # Crear un histograma utilizando plotly.graph_objects
    # Se crea una figura vacía y luego se añade un rastro de histograma
    fig = go.Figure(data=[go.Histogram(x=car_data['odometer'])])

    # Opcional: Puedes añadir un título al gráfico si lo deseas
    fig.update_layout(title_text='Distribución del Odómetro')

    # Mostrar el gráfico Plotly interactivo en la aplicación Streamlit
    # 'use_container_width=True' ajusta el ancho del gráfico al contenedor
    st.plotly_chart(fig, width='stretch')

if scat_check:
    st.write(
        'Creación de un gráfico de dispersión para el conjunto de datos de anuncios de venta de coches')

    scatter_data = car_data.dropna(subset=['odometer', 'price'])

    fig_scat = go.Figure(data=[go.Scatter(
        x=scatter_data['odometer'],
        y=scatter_data['price'],
        mode='markers'
    )])

    fig_scat.update_layout(
        title_text='Precio vs Odómetro',
        xaxis_title='Odómetro',
        yaxis_title='Precio'
    )

    st.plotly_chart(fig_scat, width='stretch')
