import requests
import json

url = "http://127.0.0.1:5000"

def download_file(filename: str) -> requests.Response:
    response = requests.post(f"{url}/download/{filename}")
    return response

def get_files() -> requests.Response:
    return requests.post(f"{url}/get_files/")

with open("downloaded_file.png", "wb") as file:
    file.write(download_file("photo_1.png").content)
    
print(json.loads(get_files().content))