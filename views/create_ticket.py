import streamlit as st 
from services.create_ticket import create_ticket

st.write("Registrar Ticket")
ticket=st.form('new_ticket')
title=ticket.text_input("Titulo del ticket") 
description=ticket.text_input("Descripción del ticket") 
priority=ticket.selectbox("Prioridad",["High","Low","Medium"]) 
submit=ticket.form_submit_button("Registrar") 

if submit: 
    data={
        "title":title,  
        "description":description, 
        "priority":priority,  
        "status":"Open"
    }
    create_ticket(data)
