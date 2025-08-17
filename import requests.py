import requests

response = requests.get("https://api.agify.io/?name=batman")
print(f"Status Code: {response.status_code}") 
print(response.text)
data = response.json()
print(data)

print(data['age','count'])