# Stock Trading Automation Project

This repository contains a set of Python scripts that automate the collection of stock price data, calculation of technical indicators, generation of trading signals, creation of visual reports and running simple backtests. The code was originally written for a personal workflow around Taiwanese and US equities and can be extended for any stock exchange that can be accessed via [yfinance](https://pypi.org/project/yfinance/).

---

## 📦 Project structure

```text
├─ data/
│  ├─ reports/          # CSV/PNG reports produced by update_macd_plot.py
│  ├─ tw/               # Taiwan stock price history CSVs
│  ├─ tw_bt/            # Taiwan stock ‘buy‑touch’ break‑out (BT) positions
│  ├─ us/               # US stock price history CSVs
│  ├─ us_bt/            # US stock BT positions
│  ├─ twlist.csv        # Taiwanese tickers list
│  └─ us_stocks.csv     # US tickers list
├─ update_price.py      # Download / incremental update of raw price data
├─ update_ta.py         # Calculate technical analysis indicators (MA, EMA, RSI, MACD, …)
├─ update_signal.py     # Generate simple buy / sell signals
├─ update_macd_plot.py  # Plot MACD charts and produce summary tables (NTOP/TTON)
├─ bttest.py            # Back‑test simple EMA‑based MACD strategy
├─ macd_bt.py           # Example of running the strategy on a live market
├─ update_code_list.py  # Convert ticker list CSVs to JSON/CSV for downstream use
├─ daily_update.sh      # Cron wrapper for Taiwan workflow
├─ daily_update_us.sh   # Cron wrapper for US workflow
├─ requirements.txt     # Python dependencies
└─ README.md            # You are reading it
```

---

## ⚙️ Installation

1. **Create a virtual environment** (recommended):

   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

> **Tip:** The only hard dependency is `yfinance`. The rest are all pure‑Python packages.

---

## 🚀 Quick start

Below are the minimal steps to get the entire pipeline running. If you only need a subset, feel free to run the individual scripts.

### 1. Download full historical data

```bash
# Taiwan
python update_price.py data/twlist.csv data/tw/ data/tw_bt/

# US
python update_price.py data/us_stocks.csv data/us/ data/us_bt/
```

### 2. Generate technical indicators

```bash
python update_ta.py
```

### 3. Create trading signals (optional)

```bash
python update_signal.py
```

### 4. Produce visual reports

```bash
python update_macd_plot.py
```

### 5. Run a back‑test (example EMA‑MACD strategy)

```bash
python bttest.py
```

---

## 🔧 Script details

| Script | Purpose | Notes |
|--------|---------|-------|
| `update_price.py` | Pulls from Yahoo Finance and saves `*.csv` files with a single header line (`Price,Close,High,Low,Open,Repaired?,Volume`). | Supports incremental updates – it will only download data that is newer than the last row in the CSV.
| `update_ta.py` | Uses `pandas_ta` to compute a pipeline of indicators (MA, EMA, RSI, MACD, ATR, KD, …) and appends them to the CSVs.
| `update_signal.py` | Simple rule engine that emits two CSVs per ticker: `_signal_buy.csv` and `_signal_sell.csv`.
| `update_macd_plot.py` | Renders MACD charts with optional Bollinger‑bands and dumps NTOP/TTON summary tables.
| `bttest.py` | Back‑test framework – currently an EMA‑based MACD strategy (EMA8 and EMA13).      |
| `macd_bt.py` | A skeleton file for real‑time execution using an OCO broker API.
| `update_code_list.py` | Generates a merged JSON of the Taiwan and US tickers to ease downstream load.
| `daily_update*.sh` | Bash wrappers that can be run from a cron job.

---

## 📊 Data format

Each price CSV is keyed by the ticker code in the filename (e.g. `AAPL.csv`). The columns are:

| Column | Description |
|--------|-------------|
| `Price` | Classic *Close* price (used for consistency with the original system).
| `Close` | Actual closing price.
| `High` | Highest price of the day.
| `Low`  | Lowest price of the day.
| `Open` | Opening price of the day.
| `Repaired?` | Flag set by `yfinance` if the price data had to be repaired.
| `Volume` | Share volume.
| `...` | Additional columns added by `update_ta.py`.

---

## 📝 License

MIT © 2024

---

## 🤝 Contributing

Feel free to fork, raise issues or submit pull requests. Any improvements to the indicator pipeline, signal logic or visualisation are welcome.
