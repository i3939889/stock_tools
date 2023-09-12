from backtesting import Backtest, Strategy
from backtesting.lib import crossover
from ta.trend import MACD
from ta import add_all_ta_features
from backtesting.test import SMA, GOOG
import pandas as pd
import numpy as np
import tulipy as ti

indicator_macd = None

def Macd(df, indicator_macd):   
    macd = indicator_macd.macd()
    return macd.squeeze()

def MacdSignal(df, indicator_macd):
    macd_signal = indicator_macd.macd_signal()
    return macd_signal.squeeze()

def MacdDiff(df, indicator_macd):
    macd_diff = indicator_macd.macd_diff()
    return macd_diff.squeeze()

def tulipy_macd(df_close, colname):
    close = df_close
    tmacd = ti.macd(close, 10, 20, 9)
    macd = pd.Series(np.pad(tmacd[0], (len(close) - len(tmacd[0]), 0), constant_values=(np.nan,)))
    macd_signal = pd.Series(np.pad(tmacd[1], (len(close) - len(tmacd[0]), 0), constant_values=(np.nan,)))
    macd_diff = pd.Series(np.pad(tmacd[2], (len(close) - len(tmacd[0]), 0), constant_values=(np.nan,)))
    return locals()[colname]

class MacdCross(Strategy):
    def init(self):
        close = self.data.Close
        self.macd = self.I(tulipy_macd, close, 'macd')
        self.macd_signal = self.I(tulipy_macd, close, 'macd_signal')
        self.macd_diff = self.I(tulipy_macd, close, 'macd_diff')

    def next(self):
        if self.macd_diff[-2] < 0 and self.macd_diff[-1] >= 0:
            self.position.close()
            self.buy()

        #elif crossover(self.macd_signal, self.macd):
        if self.macd_diff[-2] > 0 and self.macd_diff[-1] <= 0:
            self.position.close()
            self.sell()    

class SmaCross(Strategy):
    n1 = 6
    n2 = 10

    def init(self):
        close = self.data.Close
        self.sma1 = self.I(SMA, close, self.n1)
        self.sma2 = self.I(SMA, close, self.n2)

    def next(self):
        if crossover(self.sma1, self.sma2):
            self.position.close()
            self.buy()
        elif crossover(self.sma2, self.sma1):
            self.position.close()
            self.sell()


df = pd.read_csv('data/2330.csv',  header=0)
df['Date'] = pd.to_datetime(df['Date'])
df = df.set_index('Date')
indicator_macd = MACD(df['Close'], window_fast=10, window_slow=20, window_sign=9)


bt = Backtest(df, MacdCross,
              cash=10000, commission=.002,
              exclusive_orders=True)

stats = bt.run()
bt.plot()

print(stats['_trades'])
print(stats['_equity_curve'])

#print(stats['_trades'])
#print(stats['_equity_curve'])

# stats = bt.optimize(n1=range(6, 30, 2),
#                     n2=range(10, 70, 2),
#                     maximize='Equity Final [$]',
#                     constraint=lambda param: param.n1 < param.n2)

# print(stats._strategy)