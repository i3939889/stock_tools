import requests
from bs4 import BeautifulSoup

def download_tse_list():
    rtn = requests.get('https://mopsfin.twse.com.tw/opendata/t187ap03_L.csv')
    rtn.encoding = 'utf-8'
    f = open('data/twlist.csv', 'w+')
    f.write(rtn.text)
    f.close()

def download_weight100_list():
    url = 'https://stock.capital.com.tw/z/zm/zmd/zmdb.djhtm'
    rtn = requests.get(url)
    soup = BeautifulSoup(rtn.text, "html.parser")
    f = open('data/tse_weight100.csv', 'w+')
    f.write('code,cname\n')

    results = soup.find_all('td', class_='t3t1')
    for r in results:
        a = r.find('a')
        code = a.text[:4]
        name = a.text[4:]
        print(code, name)
        f.write(code + ',' + name + '\n')

    f.close()

def download_weight1000_list():
    url = 'https://www.taifex.com.tw/cht/9/futuresQADetail'
    rtn = requests.get(url)
    soup = BeautifulSoup(rtn.text, "html.parser")
    f = open('data/tse_weight1000.csv', 'w+')
    f.write('code,cname,prop\n')

    results = soup.find_all('tr')
    for r in results:
        tds = r.select('td[headers="name_a"]')
        if len(tds) < 2:
            continue

        code = tds[0].text.strip()
        name = tds[1].text.strip()
        tds = r.select('td[headers="propertion_a"]')
        prop = tds[0].text.strip()

        print(code, name, prop)
        f.write('"' + code + '","' + name + '","' + prop + '"\n')

    for r in results:
        tds = r.select('td[headers="name_b"]')
        if len(tds) < 2:
            continue

        code = tds[0].text.strip()
        name = tds[1].text.strip()
        tds = r.select('td[headers="propertion_b"]')
        prop = tds[0].text.strip()

        print(code, name, prop)
        f.write('"' + code + '","' + name + '","' + prop + '"\n')


    f.close()


def main():
    download_weight100_list()
    download_weight1000_list()
    download_tse_list()

if __name__ == '__main__':
    main()