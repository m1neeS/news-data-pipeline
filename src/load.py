from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()

# ambil URL koneksi database dari .env
DATABASE_URL = os.getenv("DATABASE_URL")

# bikin koneksi ke database
engine = create_engine(DATABASE_URL)


def create_table():
    """Bikin tabel 'articles' di database kalau belum ada"""

    query = text("""
        CREATE TABLE IF NOT EXISTS articles (
            id SERIAL PRIMARY KEY,
            source VARCHAR(255),
            title TEXT,
            description TEXT,
            url TEXT,
            published_at TIMESTAMP,
            author VARCHAR(255),
            extracted_at TIMESTAMP
        );
    """)

    # jalankan query bikin tabel
    with engine.connect() as conn:
        conn.execute(query)
        conn.commit()
        print("[OK] Tabel 'articles' siap!")


def load_to_db(df):
    """Masukin DataFrame ke tabel 'articles' di database"""

    # cek dulu berapa data yang sudah ada di database
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM articles"))
        before = result.scalar()

    # masukin data, kalau judul sudah ada maka skip (gak duplikat)
    new_count = 0
    with engine.connect() as conn:
        for _, row in df.iterrows():
            # cek apakah judul sudah ada di database
            check = conn.execute(
                text("SELECT COUNT(*) FROM articles WHERE title = :title"),
                {"title": row["title"]}
            )
            if check.scalar() == 0:
                conn.execute(
                    text("""
                        INSERT INTO articles (source, title, description, url, published_at, author, extracted_at)
                        VALUES (:source, :title, :description, :url, :published_at, :author, :extracted_at)
                    """),
                    {
                        "source": row["source"],
                        "title": row["title"],
                        "description": row["description"],
                        "url": row["url"],
                        "published_at": row["published_at"],
                        "author": row["author"],
                        "extracted_at": row["extracted_at"],
                    }
                )
                new_count += 1
        conn.commit()

    print(f"[OK] {new_count} berita baru ditambahkan ke database")
    print(f"[OK] Total di database sekarang: {before + new_count}")


# test langsung
if __name__ == "__main__":
    from extract import extract_top_headlines
    from transform import transform_articles

    # E - Extract
    raw = extract_top_headlines()

    # T - Transform
    df = transform_articles(raw)

    # L - Load
    create_table()
    load_to_db(df)