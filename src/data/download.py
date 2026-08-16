import yfinance as yf
import pandas as pd

start = "2020-01-01"
end = "2026-01-01"

tickers = ["MSFT", "AAPL", "GOOGL"]

asset_ids = {ticker : i+1 for i, ticker in enumerate(tickers)}

ticker1 = "MSFT"
ticker = yf.Ticker("MSFT")
#print(f"{ticker.get_fast_info()}")

ticker2 = "AAPL"
ticker3 = "GOOGL"

data = yf.download(ticker1, interval = "1d", start=start, end=end)

#print(f"Head \n{data.head()}")
#print(f"Tail \n{data.tail()}")
#print(f"Shape \n{data.shape}")
#print(f"Columns \n{data.columns}")
#print(f"Index \n{data.index}")
#print(f"Dtypes \n{data.dtypes}")
#print(f"Isnasum \n{data.isna().sum()}")
#print(f"Describe \n{data.describe()}")

# Goal: create a database with the following tables
# assets
# asset_id | ticker | name | asset_type | exchange | currency
# and 
# market_data
# asset_id | timestamp | open | high | low | close | volume

# assets
assets = pd.DataFrame(columns=["asset_id","ticker", "name", "asset_type", "exchange", "currency"])
new_row = pd.DataFrame({
            "asset_id" : [asset_ids[ticker1]],
            "ticker"   : [ticker1]
                          })
assets = pd.concat([assets, new_row], ignore_index=True)

# market_id
market_data = data.copy()
market_data.columns = market_data.columns.get_level_values(0)
market_data.columns.name = None
market_data = market_data.reset_index()
market_data.insert(0, "asset_id", asset_ids[ticker1])
market_data = market_data.rename(columns={
                        "Date": "timestamp",
                        "Open": "open",
                        "High": "high",
                        "Low": "low",
                        "Close": "close",
                        "Volume": "volume"})
print(f"Market Data Head: \n{market_data.head()}")

assets.to_csv("./assets_raw.csv", index=False)
market_data.to_csv("./market_data_raw.csv", index=False)
