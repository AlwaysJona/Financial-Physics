import yfinance as yf
import pandas as pd

start = "2020-01-01"
end = "2026-01-01"

tickers = ["MSFT", "AAPL", "GOOGL", "^GSPC"]

asset_ids = {ticker : i+1 for i, ticker in enumerate(tickers)}

data = yf.download(tickers, interval = "1d", start=start, end=end)

print(f"Head \n{data.head()}")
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

for ticker, asset_id in asset_ids.items():
    new_row = pd.DataFrame({
              "asset_id" : [asset_id],
              "ticker"   : [ticker],
              "name"     : [""],
              "asset_type" : [""],
              "exchange" : [""],
              "currency" : [""],
                             })
    assets = pd.concat([assets, new_row], ignore_index=True)

print(f"assets \n{assets}")

# market_id
mk_data = pd.DataFrame(columns=["asset_id", "timestamp", "open", "high", "low", "close", "volume"])
for ticker, asset_id in asset_ids.items():
    temp = data.copy()
    temp = temp.xs(ticker, level="Ticker", axis=1)
    temp.columns.name = None
    temp = temp.reset_index()
    temp.insert(0, "asset_id", asset_id)
    temp = temp.rename(columns={
                        "Date": "timestamp",
                        "Open": "open",
                        "High": "high",
                        "Low": "low",
                        "Close": "close",
                        "Volume": "volume"})
    mk_data = pd.concat([mk_data, temp], ignore_index=True)

print(f"mk_data.head() \n{mk_data.head()}")
print(f"mk_data.tail() \n{mk_data.tail()}")

assets.to_csv("./assets_raw.csv", index=False)
mk_data.to_csv("./market_data_raw.csv", index=False)

