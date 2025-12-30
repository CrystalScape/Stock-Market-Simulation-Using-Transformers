import yfinance as yf 
import pandas as pd

datas = yf.download("BMRI.JK", start="2015-01-01" , end='2025-09-25')
#datas.to_excel("Mandiri_data.xlsx")
print(datas.head())