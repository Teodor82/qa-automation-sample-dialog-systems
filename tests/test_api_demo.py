import requests

def test_public_api_get():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    resp = requests.get(url, timeout=10)
    assert resp.status_code == 200
    data = resp.json()
    assert data["id"] == 1
    assert "title" in data and isinstance(data["title"], str)
