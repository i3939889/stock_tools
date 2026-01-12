# -*- coding: utf-8 -*-
import os
import pandas as pd
import matplotlib.pyplot as plt
import cv2
import numpy as np
from datetime import datetime
from collections import defaultdict

macd_diff_csv = 'data/macd_diffs.csv'
tse_weight1000_csv = 'data/tse_weight1000.csv'
code_files = ['data/tse_weight1000.csv', 'data/tse_etfs.csv']


def get_cname(code):
    for code_file in code_files:
        df = pd.read_csv(code_file, dtype={'code': str}, header=0)
        qdf = df.loc[df['code'] == code]
        print(code)
        if qdf.empty:
            continue
        return qdf.iloc[0]['cname'] + ' ' + str(qdf.iloc[0]['prop'])
    
    return None

def plot_macd(code, cname):
    print('ploting macd:', code, cname)

    if not os.path.exists('data/tw/{0}.csv'.format(code)):
        return
    
    df = pd.read_csv('data/tw/{0}.csv'.format(code), header=0)
    plt.rcParams["figure.figsize"] = [10, 8]
    fig, axs = plt.subplots(3, 1, sharex=True)

    axs[0].plot(df['Close'])
    axs[0].plot(df['bollinger_hband'], color='gold', linestyle = ':')
    axs[0].plot(df['bollinger_lband'], color='gold', linestyle = ':')
    axs[0].plot(df['bollinger_mavg'], color='lightgray', linestyle = ':')
    axs[1].plot(df['macd'])
    axs[1].plot(df['macd_signal'])
    axs[2].plot(df['macd_diff'])
    axs[0].title.set_text('{0}'.format(code))
    axs[1].axhline(y=0, color='r', linestyle='--')
    axs[2].axhline(y=0, color='r', linestyle='--')

    for i in range(1, len(df)):
        if df.loc[i-1, 'macd_diff'] < 0 and df.loc[i, 'macd_diff'] > 0:
            axs[0].axvline(x = i, color='lightgreen', linestyle=':')
            axs[1].axvline(x = i, color='lightgreen', linestyle=':')
            axs[2].axvline(x = i, color='lightgreen', linestyle=':')

        if df.loc[i-1, 'macd_diff'] > 0 and df.loc[i, 'macd_diff'] < 0:
            axs[0].axvline(x = i, color='mistyrose', linestyle=':')
            axs[1].axvline(x = i, color='mistyrose', linestyle=':')
            axs[2].axvline(x = i, color='mistyrose', linestyle=':')

    plt.savefig('data/png/{0}.png'.format(code))
    plt.close()

def plot_macd_pngs(code_csv):
    df = pd.read_csv(code_csv, dtype={'code': str}, header=0)
    df.apply(lambda x: plot_macd(str(x['code']), str(x['cname'])), axis=1)

def concate_macd_pngs(code_csv, output_filename):
    dist = 'data/png/'
    images = []

    df = pd.read_csv(code_csv, dtype={'code': str}, header=0)
    df.apply(lambda x: images.append(cv2.imread(dist + str(x['code']) + '.png')), axis=1)

    img_v = cv2.vconcat(images)
    cv2.imwrite(output_filename, img_v)

def generate_macd_html(code_csv, output_filename):
    dist = '../png/'
    f = open(output_filename, 'w+')

    df = pd.read_csv(code_csv, dtype={'code': str}, header=0)
    df.apply(lambda x: f.write('<tr><td align="center"><h3>{1}</h3></td><td align="center"><h3>{2}</h3></td></tr><tr><td><img src="{0}"></img></td></tr>'.format(dist + str(x['code']) + '.png', get_cname(str(x['code'])), str(x['code']))), axis=1)
    f.write('</table></body></html>')
    f.close()

def main():
    macd_diff_csv = sys.argv[1]
    code_files = sys.argv[2:]

    for filename in code_files:
        plot_macd_pngs(filename)

    macd_ntop_csv = 'data/reports/macd_ntop_' + datetime.now().strftime('%Y%m%d') + '.csv'
    macd_tton_csv = 'data/reports/macd_tton_' + datetime.now().strftime('%Y%m%d') + '.csv'
    #macd_ntop_png = 'data/reports/macd_ntop_' + datetime.now().strftime('%Y%m%d') + '.png'
    #macd_tton_png = 'data/reports/macd_tton_' + datetime.now().strftime('%Y%m%d') + '.png'
    macd_ntop_html = 'data/reports/macd_ntop_' + datetime.now().strftime('%Y%m%d') + '.html'
    macd_tton_html = 'data/reports/macd_tton_' + datetime.now().strftime('%Y%m%d') + '.html'

    #concate_macd_pngs(macd_ntop_csv, macd_ntop_png)
    #concate_macd_pngs(macd_tton_csv, macd_tton_png)
    generate_macd_html(macd_ntop_csv, macd_ntop_html)
    generate_macd_html(macd_tton_csv, macd_tton_html)

if __name__ == '__main__':
    main()