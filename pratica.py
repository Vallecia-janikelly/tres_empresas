import streamlit as st
st.title("Empresas parceiras")
col1,col2,col3 = st.columns(3)
with col1:
  st.image("apple.logo.jpeg" , use_container_width=True)
  st.title("Apple")
  st.link_button("Acessar"," https://www.apple.com/br/")
  st.write("Apple anteriormente Apple Computer é uma empresa multinacional norte-americana que tem o objetivo de projetar e comercializar produtos eletrônicos de consumo, software de computador e computadores pessoais. ")

with col2:
  st.image("netflix-logo.jpg", use_container_width=True)
  st.title("Netflix")
  st.link_button("Acessar"," https://help.netflix.com/pt/node/412")
  st.write(" A Netflix é a principal plataforma de streaming por assinatura do mundo. Ela permite assistir a uma vasta biblioteca de filmes, séries, documentários e produções originais pela internet")

with col3:
  st.image("spacex.jpg", use_container_width=True)
  st.title("Spacex")
  st.link_button("Acessar"," https://www.spacex.com/")
  st.write("Space Exploration Technologies Corp., cujo nome comercial é SpaceX, é uma fabricante estadunidense de sistemas aeroespaciais, transporte espacial e comunicações com sede em Boca Chica, perto de Brownsville, no Texas.")
