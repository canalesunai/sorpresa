import streamlit as st
import pandas as pd
import time

# Configuració de la pàgina
st.set_page_config(page_title="Sopar Secret", page_icon="🍴", layout="centered")

# Estil personalitzat
st.markdown("""
    <style>
    .main {
        background-color: #fffaf0;
    }
    .stButton>button {
        width: 100%;
        border-radius: 20px;
        height: 3em;
        background-color: #e63946;
        color: white;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("Cercador de Destins Especials")
st.write("Hola reina, introdueix les coordenades del paper per descobrir la nostra pròxima parada...")

# Entrades de coordenades
col1, col2 = st.columns(2)
with col1:
    lat_input = st.number_input("Latitud", format="%.7f", value=0.0)
with col2:
    lon_input = st.number_input("Longitud", format="%.7f", value=0.0)

# Coordenades reals de 83.3 Terrace Bar
LAT_REAL = 41.3946363
LON_REAL = 2.1625274

if st.button("REVELAR EL SECRET"):
    # Validació amb un marge d'error mínim
    if abs(lat_input - LAT_REAL) < 0.0001 and abs(lon_input - LON_REAL) < 0.0001:
        with st.spinner('Localitzant el destí...'):
            time.sleep(2)
            st.balloons()
            st.success("¡COORDENADES CORRECTES!")
            st.subheader("Anem a sopar a la terrassa 83.3 del Passeig de Gràcia!")
            
            # Mostrar mapa
            map_data = pd.DataFrame({'lat': [LAT_REAL], 'lon': [LON_REAL]})
            st.map(map_data)
            
            st.write("### Prepara't, que ens anem de sopar!")
            st.info("Ens espera una de les millors vistes de Barcelona.")
    else:
        st.error("Aquestes coordenades no semblen correctes... Revisa bé el paper!")
