import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Configuración de la página (Opcional, pero le da un toque profesional)
st.set_page_config(page_title="Dashboard de Vehículos", page_icon="🚗", layout="centered")

# 2. Encabezado principal
st.header('Cuadro de Mandos: Análisis de Anuncios de Vehículos')
st.markdown("""
Esta aplicación web interactiva te permite explorar el conjunto de datos de anuncios de coches en EE.UU. 
Selecciona las opciones de abajo para visualizar distribuciones y relaciones clave en los datos.
""")


# 3. Carga de datos
@st.cache_data
def load_and_clean_data():
    # 1. Leer el archivo original
    df = pd.read_csv('vehicles_us.csv')
    
    # 2. Aplicar la limpieza que ya validaste en el notebook
    df['is_4wd'] = df['is_4wd'].fillna(0)
    df['paint_color'] = df['paint_color'].fillna('unknown')
    df['odometer'] = df['odometer'].fillna(df['odometer'].median())
    df['model_year'] = df['model_year'].fillna(df['model_year'].median())
    df['cylinders'] = df['cylinders'].fillna(df['cylinders'].median())
    
    # 3. Cambiar tipos de datos
    df['model_year'] = df['model_year'].astype(int)
    df['cylinders'] = df['cylinders'].astype(int)
    
    return df

# Cargamos los datos ya limpios
car_data = load_and_clean_data()



# 4. Sección de control: Casillas de verificación
st.subheader('Herramientas de Visualización')

# Crear dos columnas para que las casillas queden alineadas horizontalmente
col1, col2 = st.columns(2)

with col1:
    build_histogram = st.checkbox('Mostrar Histograma del Odómetro')

with col2:
    build_scatter = st.checkbox('Mostrar Gráfico de Dispersión')

# 5. Lógica de renderizado de gráficos
if build_histogram:
    st.write('### Distribución del kilometraje (Odómetro)')
    # Usamos plotly.express (px) por ser más directo y moderno
    fig_hist = px.histogram(
        car_data, 
        x='odometer', 
        title="Frecuencia de vehículos según su kilometraje",
        labels={'odometer': 'Kilometraje (Millas)', 'count': 'Cantidad de Vehículos'},
        color_discrete_sequence=['#636EFA']
    )
    st.plotly_chart(fig_hist, use_container_width=True)

if build_scatter:
    st.write('### Relación entre Precio y Kilometraje')
    # Gráfico de dispersión para ver cómo afecta el kilometraje al precio
    fig_scatter = px.scatter(
        car_data, 
        x='odometer', 
        y='price', 
        title="Precio vs. Kilometraje",
        labels={'odometer': 'Kilometraje (Millas)', 'price': 'Precio (USD)'},
        opacity=0.5
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

st.write("Repositorio GitHub:")
st.write("https://github.com/fernanditoohernandez-pixel/Vehicles---project")