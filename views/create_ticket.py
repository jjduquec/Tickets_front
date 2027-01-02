import streamlit as st 
from services.create_ticket import create_ticket

st.write("Registrar Ticket")
ticket=st.form('new_ticket',clear_on_submit=True)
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
    response=create_ticket(data) 
    if response.status_code==201:  
        id=((response.json())['ticket'])['id']  
        st.success(f"Ticket creado , id : {id}")
        
