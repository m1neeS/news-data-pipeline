import pandas as pd
from datetime import datetime


def transform_articles(raw_articles):
    """Bersihin & rapiin data mentah dari API jadi DataFrame"""

    cleaned = []

    for article in raw_articles:
        cleaned.append({
            # ambil nama sumber berita
            "source": article["source"]["name"],

            # ambil judul, kalau kosong isi "No Title"
            "title": article.get("title", "No Title"),

            # ambil deskripsi singkat
            "description": article.get("description", "No Description"),

            # ambil link berita
            "url": article.get("url", ""),

            # ubah waktu dari string jadi datetime object
            "published_at": parse_date(article.get("publishedAt", "")),

            # ambil nama penulis, kalau gak ada isi "Unknown"
            "author": article.get("author", "Unknown") or "Unknown",

            # tandai kapan data ini diproses
            "extracted_at": datetime.now(),
        })

    # ubah jadi DataFrame (tabel)
    df = pd.DataFrame(cleaned)
    print(f"[1] Setelah DataFrame: {len(df)} baris")

    # buang berita yang judulnya duplikat
    df = df.drop_duplicates(subset="title", keep="first")
    print(f"[2] Setelah drop duplikat: {len(df)} baris")

    # buang berita yang judulnya kosong atau "[Removed]"
    df = df[df["title"] != "[Removed]"]
    print(f"[3] Setelah buang [Removed]: {len(df)} baris")

    df = df[df["title"] != "No Title"]
    print(f"[4] Setelah buang No Title: {len(df)} baris")

    # reset index biar rapi
    df = df.reset_index(drop=True)

    print(f"[OK] Transform selesai! {len(df)} berita bersih")
    return df


def parse_date(date_string):
    """Ubah string tanggal dari API jadi datetime object"""
    try:
        return datetime.strptime(date_string, "%Y-%m-%dT%H:%M:%SZ")
    except:
        return None


# test langsung
if __name__ == "__main__":
    # import fungsi extract yang tadi kita buat
    from extract import extract_top_headlines

    # ambil data mentah
    raw = extract_top_headlines()

    # bersihin datanya
    df = transform_articles(raw)

    # lihat hasilnya
    print("\nPreview data:")
    print(df[["title", "source", "published_at"]].to_string())
    print(f"\nKolom: {list(df.columns)}")
    print(f"Total baris: {len(df)}")