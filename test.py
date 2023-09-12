import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import tulipy as ti

from ta import add_all_ta_features
from ta.trend import MACD

def save_tse_csv(twcode, period, interval):
    df = yf.download(tickers = "{0}.TW".format(twcode),
            period = period,         
            interval = interval,       # trading interval
            prepost = False,       # download pre/post market hours data?
            repair = True)         # repair obvious price errors e.g. 100x?

def get_tse_data(twcode, period, interval):
    df = yf.download(tickers = "{0}.TW".format(twcode),  # list of tickers
            period = period,         # time period
            interval = interval,       # trading interval
            prepost = False,       # download pre/post market hours data?
            repair = True)         # repair obvious price errors e.g. 100x?
        

def ta_macd(df):
    indicator_macd = MACD(df['Close'], window_fast=12, window_slow=26, window_sign=9, fillna=False)
    df['macd_diff'] = indicator_macd.macd_diff()
    df['macd'] = indicator_macd.macd()
    df['macd_signal'] = indicator_macd.macd_signal()
    return df

def tulipy_macd(df):
    close = df['Close'].values
    macd = ti.macd(close, 10, 20, 9)
    df['macd'] = pd.Series(np.pad(macd[0], (len(close) - len(macd[0]), 0), constant_values=(np.nan,)))
    df['macd_signal'] = pd.Series(np.pad(macd[1], (len(close) - len(macd[0]), 0), constant_values=(np.nan,)))
    df['macd_diff'] = pd.Series(np.pad(macd[2], (len(close) - len(macd[0]), 0), constant_values=(np.nan,)))
    return df

df = yf.download(tickers = "0050.TW",  # list of tickers
            period = "24mo",         # time period
            interval = "1d",       # trading interval
            prepost = False,       # download pre/post market hours data?
            repair = True)         # repair obvious price errors e.g. 100x?

df.to_csv('data/2330.csv')

# df = add_all_ta_features(df, open="Open", high="High", low="Low", close="Close", volume="Volume", fillna=False)
df = pd.read_csv('data/2330.csv',  header=0)
df = tulipy_macd(df)

df['Date'] = pd.to_datetime(df['Date'])
df = df.set_index('Date')

print(df)

# plt.style.use("seaborn")
# plt.rcParams["figure.figsize"] = [8, 6]

# width = 0.35

# fig, axs = plt.subplots(2, 1)
# axs[0].plot(df['Close'])
# axs[1].plot(df['macd_diff'])
# axs[0].title.set_text('2330 price')
# axs[1].title.set_text('macd diff')
# axs[1].axhline(y=0, color='r', linestyle='--')

# plt.savefig('data/png/test.png')


