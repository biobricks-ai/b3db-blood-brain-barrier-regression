import requests
import os

url = "https://raw.githubusercontent.com/theochem/B3DB/main/B3DB/B3DB_regression.tsv"
output_path = "download/B3DB_regression.tsv"

def download_file(url, output_path):
    response = requests.get(url)
    response.raise_for_status()
    
    with open(output_path, 'wb') as f:
        f.write(response.content)

if __name__ == "__main__":
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    print(f"Downloading {url} to {output_path}...")
    download_file(url, output_path)
    print("Download complete.")
