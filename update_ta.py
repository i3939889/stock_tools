import os
import pandas as pd
from ta import add_all_ta_features
from ta.trend import MACD
from ta.volatility import BollingerBands
from datetime import datetime
import sys

price_dist = 'data/tw/'

def upd_bband(df):
    indicator = BollingerBands(df['Close'], window=20, window_dev=2, fillna=False)
    df['bollinger_hband'] = indicator.bollinger_hband()
    df['bollinger_lband'] = indicator.bollinger_lband()
    df['bollinger_mavg'] = indicator.bollinger_mavg()
    df['bollinger_wband'] = indicator.bollinger_wband()
    
    return df

def upd_macd(df):
    indicator_macd = MACD(df['Close'], window_fast=10, window_slow=20, window_sign=9)
    df['macd_diff'] = indicator_macd.macd_diff()
    df['macd'] = indicator_macd.macd()
    df['macd_signal'] = indicator_macd.macd_signal()
    return df

def main():
    for filename in os.listdir(price_dist):
        f = os.path.join(price_dist, filename)

        if not os.path.isfile(f):
            continue

        if not 'csv' in filename:
            continue

        print(filename)
        df = pd.read_csv(f, header=0)

        # update tas
        mdf = upd_macd(df)
        mdf = upd_bband(df)
        mdf.to_csv(os.path.join(price_dist, filename), index=False)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        price_dist = sys.argv[1]
    else:
        price_dist = 'data/tw/'
        
    main()


