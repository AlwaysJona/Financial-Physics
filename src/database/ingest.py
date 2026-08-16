from src.connection import *

assets_path = "./src/data/assets_raw.csv"
market_data_path ="./src/data/market_data_raw.csv"

ingest_assets(assets_path)
ingest_market_data(market_data_path)

