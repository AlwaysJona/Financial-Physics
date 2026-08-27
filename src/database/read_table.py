import pandas as pd
from src.connection import select_table
import matplotlib.pyplot as plt

table = select_table("returns")

print(table["log_return"][:5])

fig, ax = plt.subplots()
ax.bar(table["timestamp"][1:], table["log_return"][1:])
ax.grid()
plt.show()


