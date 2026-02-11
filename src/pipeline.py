from prefect import flow, task
from prefect.tasks import task_input_hash
from datetime import timedelta
from extract import extract_top_headlines
from transform import transform_articles
from load import create_table, load_to_db


@task(name="Extract Berita", retries=2, retry_delay_seconds=10)
def extract_task(country="us", category="technology", page_size=10):
    """Ambil data mentah dari API"""
    return extract_top_headlines(country, category, page_size)


@task(name="Transform Berita")
def transform_task(raw_articles):
    """Bersihin data mentah jadi DataFrame"""
    return transform_articles(raw_articles)


@task(name="Load ke Database")
def load_task(df):
    """Masukin data bersih ke PostgreSQL"""
    create_table()
    load_to_db(df)


@flow(name="News ETL Pipeline", log_prints=True)
def news_pipeline(
    categories=["technology", "business", "science"],
    country="us",
    page_size=10
):
    """Pipeline utama: ambil berita dari beberapa kategori"""

    total_loaded = 0

    for category in categories:
        print(f"\n--- Kategori: {category} ---")

        # E - Extract
        raw = extract_task(country, category, page_size)

        # T - Transform
        df = transform_task(raw)

        # L - Load
        load_task(df)

    print("\n[DONE] Semua kategori selesai diproses!")


if __name__ == "__main__":
    news_pipeline()