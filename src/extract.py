import requests # buat panggil API(ambil data dari internet)
import os  # buat akses file ke system & env variable
from dotenv import load_dotenv # baca file .env

# load isi file
load_dotenv()

# amnil api key
API_KEY = os.getenv("NEWS_API_KEY")

# alamat dasar api
BASE_URL = "https://newsapi.org/v2"

def extract_top_headlines(country="us", category="technology", page_size = 10):
    """Ambil Berita dari newsAPI berdasarkan negara dan kategori"""

    # endpoint yang mau di hit
    url = f"{BASE_URL}/top-headlines"

    # parameter yang di kirim  ke API
    params = {
        "country":country,
        "category": category,
        "pageSize": page_size,
        "apiKey": API_KEY,
    }


    # kirim request ke API
    response = requests.get(url, params=params)

    #cek apakah berhasil
    if response.status_code == 200:
        data = response.json()
        articles = data.get("articles", [])
        print(f" Berhasil ambil {len(articles)} berita !")
        return articles
    else:
        print(f"Gagal! status code: {response.status_code}")
        print(response.json())
        return []
    
if __name__ == "__main__":
    # ambil berita
    articles = extract_top_headlines()

    # tampilkan 1 per 1 
    for i, article in enumerate(articles, 1):
        print(f"\n--- Berita {i} ---")
        print(f"Judul : {article['title']}")
        print(f"Sumber: {article['source']['name']}")
        print(f"Waktu : {article['publishedAt']}")