import os
import psycopg
from dotenv import load_dotenv

# load environment variables
load_dotenv()

def run_psql(sql_path):
    with open(sql_path) as f:
        sql = f.read()

    with psycopg.connect(
            host = os.environ["PGHOST"],
            port = os.environ["PGPORT"],
            dbname = os.environ["PGDATABASE"],
            user = os.environ["PGUSER"],
            password = os.environ["PGPASSWORD"],
    ) as conn:
        conn.execute(sql)

def ingest_assets(raw_path):
    with psycopg.connect(
            host = os.environ["PGHOST"],
            port = os.environ["PGPORT"],
            dbname = os.environ["PGDATABASE"],
            user = os.environ["PGUSER"],
            password = os.environ["PGPASSWORD"],
    ) as conn:
        with conn.cursor() as cur:
            with cur.copy(
                    "COPY assets FROM STDIN WITH (FORMAT csv, HEADER true)"
            ) as copy:
                with open(raw_path, "rb") as f:
                    while data := f.read(8192):
                        copy.write(data)

def ingest_market_data(raw_path):
    with psycopg.connect(
            host = os.environ["PGHOST"],
            port = os.environ["PGPORT"],
            dbname = os.environ["PGDATABASE"],
            user = os.environ["PGUSER"],
            password = os.environ["PGPASSWORD"],
    ) as conn:
        with conn.cursor() as cur:
            with cur.copy(
                    "COPY market_data FROM STDIN WITH (FORMAT csv, HEADER true)"
            ) as copy:
                with open(raw_path, "rb") as f:
                    while data := f.read(8192):
                        copy.write(data)
    
    
