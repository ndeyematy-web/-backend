import requests

# Test de l'API
url = "http://localhost:5000/predict"
files = {"image": open("static/images/1085182_w1200h630c1cx1046cy710.jpg", "rb")}
response = requests.post(url, files=files)
print("Status code:", response.status_code)
print("Response text:", response.text)