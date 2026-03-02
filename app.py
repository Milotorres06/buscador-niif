import streamlit as st
import pandas as pd

st.set_page_config(page_title="Buscador NIIF", layout="wide")
st.title("🔎 Buscador Público - NIIF")

@st.cache_data
def cargar_datos():
    df = pd.read_csv("BASE_UNIFICADA_NIIF.csv")
    df.columns = df.columns.str.lower()
    return df

df = cargar_datos()

busqueda = st.text_input("Buscar nombre, cédula o cualquier texto")

if busqueda:
    filtro = df.apply(
        lambda row: row.astype(str).str.contains(busqueda, case=False).any(),
        axis=1
    )
    resultado = df[filtro]
else:
    resultado = df

st.write(f"Resultados encontrados: {len(resultado)}")
st.dataframe(resultado, use_container_width=True)