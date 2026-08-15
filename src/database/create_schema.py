import os
import psycopg
from dotenv import load_dotenv

load_dotenv()

schema_path = "../../sql/schema.sql"

with open(schema_path) as f:
    schema = f.read()

with psycopg.connect(
        host = os.environ["PGHOST"],
        port = os.environ["PGPORT"],
        dbname = os.environ["PGDATABASE"],
        user = os.environ["PGUSER"],
        password = os.environ["PGPASSWORD"],
) as conn:
    conn.execute(schema)
