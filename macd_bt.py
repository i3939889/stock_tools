import os
from backtesting import Backtest, Strategy
from backtesting.lib import TrailingStrategy
import pandas as pd
import numpy as np
import tulipy as ti

tw_price_dist = 'data/tw_bt/'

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
            self.buy(size=.2)

        if self.macd_diff[-2] > 0 and self.macd_diff[-1] <= 0:
            self.position.close()
            self.sell(size=.2)    

def btloop(strategy: Strategy, price_dist: str):
    for filename in os.listdir(price_dist):
        f = os.path.join(price_dist, filename)

        if not os.path.isfile(f):
            continue
        if not 'csv' in filename:
            continue

        print('backtesting:', filename)
        
        df = pd.read_csv(f, header=0)
        df['Date'] = pd.to_datetime(df['Date'])
        df = df.set_index('Date')
        df = df.dropna()
        bt = Backtest(df, strategy,
              cash=100000, commission=.002,
              trade_on_close=True,
              exclusive_orders=True)
        
        stats = bt.run()
        stats['_trades'].to_csv('data/bt/' + filename)    

def main():
    btloop(MacdCross, tw_price_dist)

if __name__ == '__main__':
    main()