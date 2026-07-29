import sys
import pandas as pd
import numpy as np
import matplotlib
import yfinance as yf

print("Python    :", sys.version.split()[0])
print("pandas    :", pd.__version__)
print("numpy     :", np.__version__)
print("matplotlib:", matplotlib.__version__)

# Confirm live data access actually works
uso = yf.Ticker("USO").history(period="5d")
print("\nLast USO closes:")
print(uso["Close"].round(2))