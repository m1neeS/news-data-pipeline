# News Data Pipeline

End-to-end ETL pipeline yang mengambil berita dari NewsAPI, membersihkan data, dan menyimpannya ke PostgreSQL. Dijadwalkan dan dimonitor menggunakan Prefect.

## Architecture
```
NewsAPI (Source)
    |
    v
[Extract] -- requests, REST API
    |
    v
[Transform] -- pandas, data cleaning
    |
    v
[Load] -- SQLAlchemy, PostgreSQL
    |
    v
[Orchestration] -- Prefect (scheduling, monitoring, retry)
```

## Tech Stack

- **Python** — bahasa utama
- **PostgreSQL** — database penyimpanan
- **Docker & Docker Compose** — containerization
- **Prefect** — workflow orchestration
- **SQLAlchemy** — ORM database
- **Pandas** — data transformation

## Quick Start

1. Clone repo
```bash
git clone https://github.com/USERNAME/news-data-pipeline.git
cd news-data-pipeline
```

2. Buat file `.env`
```
NEWS_API_KEY=your_api_key_here
DATABASE_URL=postgresql://pipeline_user:pipeline_pass@127.0.0.1:5433/news_db
```

3. Jalankan dengan Docker
```bash
docker-compose up -d
```

4. Atau jalankan manual
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cd src
python pipeline.py
```

## Pipeline Flow

1. **Extract** — Ambil berita dari NewsAPI (technology, business, science)
2. **Transform** — Bersihkan data: hapus duplikat, handle null, parse tanggal
3. **Load** — Simpan ke PostgreSQL dengan anti-duplikat

## Features

- Anti-duplikat: berita yang sama tidak akan dimasukkan dua kali
- Auto-retry: jika API gagal, otomatis coba lagi 2 kali
- Multi-kategori: ambil berita dari beberapa kategori sekaligus
- Containerized: semua berjalan di Docker