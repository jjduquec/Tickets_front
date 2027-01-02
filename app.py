import streamlit as st 


pages=[
    st.Page("views/home.py",title="Inicio",default=True), 
    st.Page("views/create_ticket.py",title="Crear Ticket")
]


st.navigation(pages).run()