import requests

url = "http://127.0.0.1:5000/predict"

test1 = {"action": 9,
         "romance": 1,
         "comedy": 4,
         "scifi": 7,
         "horror":2}

try:
    response = requests.post(url, json=test1)
    print(response.json())
except Exception as e:
    print(f"error : {e}")