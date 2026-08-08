import requests
from datetime import datetime 


USERNAME = "xxxxasona"
TOKEN = "xxxxxjdfskhds"
GRAPH_ID = "graph1"

pixela_endpoint = "https://pixe.la/v1/users"

user_params = {
    "token": TOKEN ,
    "username": USERNAME,
    "agreeTermsOfService" :"yes",
    "notMinor" : "yes",
    }

response = requests.post(url=pixela_endpoint,  json=user_params)
print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id":GRAPH_ID,
    "name":"Cycling Graph",
    "unit":"km",
    "type":"float",
    "color": "ajisai"
    }

headers = {
    "X-USER-TOKEN" : TOKEN
    }

response = requests.post(url=graph_endpoint, json = graph_config, headers = headers)
print(response.text)


pixel_creation_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

today = datetime.now()


pixel_data = {
    "date" : today.strftime("%Y%m%d"),
    "quantity" : input("How many kilometers did you cucyle today?"),
    }
response = requests.post(url=pixel_creation_endpoint,json=pixel_data,headers = headers)
print(response.text)


update_endpoint = f"{pixela_endpoint}/{username}/graphs/{GRAPH_ID}/{today.strftime('%y%m%d')}"
new_pixel_data = {
    "quantity" :"4.5",
}
response = requests.put(url=update_endpoint,json=new_pixel_data)
print(response)

delete_endpoint = f"{pixela_endpoint}/{username}/graphs/{GRAPH_ID}/{today.strftime('%y%m%d')}"

response = requests.delete(url=delete_endpopint,headers=headers)

print(response.text)



























    
    





