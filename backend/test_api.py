import requests

# Test the generate_quiz endpoint
url = "http://localhost:8000/generate_quiz"
data = {
    "url": "https://en.wikipedia.org/wiki/Artificial_intelligence"
}

try:
    response = requests.post(url, json=data)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"Error: {e}")
