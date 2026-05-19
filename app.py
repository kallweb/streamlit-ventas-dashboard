import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Título
st.title("Dashboard de Ventas")

# Leer datos
df = pd.read_csv("ventas.csv")

# Mostrar tabla
st.subheader("Datos de ventas")
st.dataframe(df)

# Métricas
total_ventas = df["Ventas"].sum()
producto_top = df.loc[df["Ventas"].idxmax(), "Producto"]

col1, col2 = st.columns(2)

col1.metric("Total Ventas", f"S/ {total_ventas}")
col2.metric("Producto Más Vendido", producto_top)

# Filtro
categoria = st.selectbox(
    "Selecciona una categoría",
    df["Categoria"].unique()
)

df_filtrado = df[df["Categoria"] == categoria]

# Mostrar datos filtrados
st.subheader("Ventas por categoría")
st.dataframe(df_filtrado)

# Gráfico
fig, ax = plt.subplots()

ax.bar(df_filtrado["Producto"], df_filtrado["Ventas"])

ax.set_xlabel("Producto")
ax.set_ylabel("Ventas")
ax.set_title("Ventas por Producto")

st.pyplot(fig)

# Footer
st.write("Proyecto desarrollado con Streamlit y Python")