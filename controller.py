import requests

url="http://tickets-api:8000"

def create_ticket(ticket_data):
    try:
        response=requests.post(f"{url}/ticket",json=ticket_data,timeout=5) 
        print(response.status_code) 
        print(response.json())
    except requests.HTTPError as error: 
        print(error.response.status_code)
        print(error.response.response_text)  

    