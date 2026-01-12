import os
import pandas as pd
from ta import add_all_ta_features
from ta.trend import MACD
from datetime import datetime
import sys

dist = 'data/tw/'
prefix = 'tw_'

MACD_SIG_NTOP = 0 # macd signal, diff from negtive to positive
MACD_SIG_TTON = 1 # macd signal, diff from positive to negtive

def upd_macd_signal_list(signal_option, signal_range_ticks, output_filename):
    rf = open('data/tmp/macd_diffs.csv', 'w+')
    rf.write('code,macd_diff\n')

    for filename in os.listdir(dist):
        print('processing macd signal:', filename)

        f = os.path.join(dist, filename)
        code = filename.split('.')[0]

        if not os.path.isfile(f):
            continue

        if not 'csv' in filename:
            continue

        # Read CSV, skipping the first 3 rows which contain headers
        df = pd.read_csv(f, skiprows=3, header=None)
        # Assign column names based on the original structure
        df.columns = ['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 'Repaired?', 'macd', 'macd_signal', 'macd_diff', 'bollinger_hband', 'bollinger_lband', 'bollinger_mavg', 'bollinger_wband']
        
        # Convert columns to numeric where needed
        numeric_cols = ['macd_diff', 'macd', 'macd_signal']
        for col in numeric_cols:
            if col in df.columns:
                df[col] = pd.to_numeric(df[col], errors='coerce')
        
        # Drop rows with NaN values in macd_diff
        df = df.dropna(subset=['macd_diff'])
        
        if len(df) < 3:  # Need at least 3 data points
            continue
            
        max_val = df['macd_diff'].max()
        min_val = df['macd_diff'].min()
        intv = (abs(min_val)) / 3

        diff0 = df.iloc[-3]['macd_diff']
        diff1 = df.iloc[-2]['macd_diff']
        diff2 = df.iloc[-1]['macd_diff']

        if signal_option == MACD_SIG_NTOP:
            if diff1 < 0 and diff2 >= 0:
                rf.write(code + ', ' + str(diff2) + '\n')

            # if diff0 < 0 and diff1 >= 0:
            #    rf.write(code + ', ' + str(diff2) + '\n')

        if signal_option == MACD_SIG_TTON:
            if diff1 > 0 and diff2 <= 0:
                rf.write(code + ', ' + str(diff2) + '\n')

            # if diff0 > 0 and diff1 <= 0:
            #    rf.write(code + ', ' + str(diff2) + '\n')
    
    rf.close()

    df = pd.read_csv('data/tmp/macd_diffs.csv', dtype={'code': str}, header=0)
    # sdf = df.sort_values(by=['macd'], ascending=False)
    df.to_csv('data/reports/{0}'.format(output_filename), index=None)


def main():
    sdtr = datetime.now().strftime('%Y%m%d')

    # update signal list
    output_file_name = '{1}macd_ntop_{0}.csv'.format(sdtr, prefix)
    upd_macd_signal_list(MACD_SIG_NTOP, 3, output_file_name)

    output_file_name = '{1}macd_tton_{0}.csv'.format(sdtr, prefix)
    upd_macd_signal_list(MACD_SIG_TTON, 3, output_file_name)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        dist = sys.argv[1]
        prefix = sys.argv[2]
    else:
        dist = 'data/us/'
        prefix = 'us_'

    main()