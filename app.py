import pandas as pd
import plotly.express as px
import streamlit as st

st.header('Dashboard de Anúncios de Vendas de Carros')
st.write('Análise exploratória...')

car_data = pd.read_csv('vehicles_us.csv')

hist_button = st.button('Criar histograma')
if hist_button:
    st.write('Criando um histograma...')
    fig = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig, use_container_width=True)

scatter_button = st.button('Criar gráfico de dispersão')
if scatter_button:
    st.write('Criando gráfico...')
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)

# optional checkboxes
build_histogram = st.checkbox('Criar histograma (checkbox)')
if build_histogram:
    fig = px.histogram(car_data, x='odometer')
    st.plotly_chart(fig, use_container_width=True)

build_scatter = st.checkbox('Criar gráfico de dispersão (checkbox)')
if build_scatter:
    fig = px.scatter(car_data, x='odometer', y='price')
    st.plotly_chart(fig, use_container_width=True)