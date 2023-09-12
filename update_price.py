import yfinance as yf
import pandas as pd
import time

list = 'data/twlist.csv'
dist = 'data/tw/'
dist_bt = 'data/tw_bt/'
DELAY = 0.5

code_files = ['data/tse_etfs.csv', 'data/tse_weight1000.csv']

def do_save(code, cname):
    print(code, cname)
    save_tse_csv(code, '36mo', '1d', dist_bt)
    time.sleep(DELAY)
    save_tse_csv(code, '6mo', '1d', dist)
    time.sleep(DELAY)

def save_tse_csv(twcode, period, interval, target):
    try:
        df = yf.download(tickers = "{0}.TW".format(twcode),
                period = period,         
                interval = interval,       # trading interval
                prepost = False,       # download pre/post market hours data?
                repair = True)         # repair obvious price errors e.g. 100x?
        if df.shape[0] > 1:
            df.to_csv(target + str(twcode) + '.csv')
    except:
        print('downloading {0} error!'.format(twcode))
        return None

def main():
    for filename in code_files:
        df = pd.read_csv(filename, dtype={'code': str}, header=0)
        df.apply(lambda x: do_save(x['code'], x['cname']), axis=1)

if __name__ == '__main__':
    main()