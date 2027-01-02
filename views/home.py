import streamlit as st  


st.title("Administracion de tickets") 
col1,col2=st.columns(2) 

with col1:  
    if st.button("Crear Ticket",width="stretch"): 
        st.switch_page("views/create_ticket.py") 


