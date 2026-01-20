import streamlit as st
import pandas as pd

st.set_page_config(page_title="SuperMarket Amador", layout="wide")

if 'carrito' not in st.session_state:
    st.session_state.carrito = pd.DataFrame(columns=["Producto", "Precio Unitario", "Cantidad", "Subtotal"])

st.title("SuperMarket Amador")

col1, col2 = st.columns([2, 1])

with col1:
    st.header("Agregar Productos")
    with st.container(border=True):
        nombre = st.text_input("Nombre del producto")
        precio = st.number_input("Precio unitario ($)", min_value=0.0, format="%.2f")
        cantidad = st.number_input("Cantidad", min_value=1, step=1)
        
        if st.button("Agregar Producto"):
            if nombre:
                subtotal = precio * cantidad
                nuevo = pd.DataFrame({
                    "Producto": [nombre],
                    "Precio Unitario": [precio],
                    "Cantidad": [cantidad],
                    "Subtotal": [subtotal]
                })
                st.session_state.carrito = pd.concat([st.session_state.carrito, nuevo], ignore_index=True)
                st.rerun()

with col2:
    st.header("Impuesto")
    st.info("Impuesto fijo: 15%")

st.header("Productos en el Carrito")

if st.session_state.carrito.empty:
    st.info("No hay productos en el carrito...")
else:
    st.table(st.session_state.carrito)
    
    neto = st.session_state.carrito["Subtotal"].sum()
    impuesto = neto * 0.15
    total = neto + impuesto
    
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Subtotal", f"${neto:.2f}")
    col_b.metric("Impuesto (15%)", f"${impuesto:.2f}")

col_c.metric("Total", f"${total:.2f}")

