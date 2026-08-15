import yfinance as yf

start = "2020-01-01"
end = "2026-01-01"

ticker1 = "MSFT"
ticker2 = "AAPL"
ticker3 = "GOOG"
data = yf.download(ticker1, interval = "1d", start=start, end=end)

print(f"Head \n{data.head()}")
print(f"Tail \n{data.tail()}")
print(f"Shape \n{data.shape}")
print(f"Columns \n{data.columns}")
print(f"Index \n{data.index}")
print(f"Dtypes \n{data.dtypes}")
print(f"Isnasum \n{data.isna().sum()}")
print(f"Describe \n{data.describe()}")
