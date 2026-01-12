import yfinance as yf
import pandas as pd
import time
import sys

list = 'data/twlist.csv'
dist = 'data/tw/'
dist_bt = 'data/tw_bt/'
DELAY = 0.5

def do_save(code, cname, dist, dist_bt):
    print(code, cname)
    save_tse_csv(code, '2y', '1d', dist_bt)
    time.sleep(DELAY)
    save_tse_csv(code, '2y', '1d', dist)
    time.sleep(DELAY)

def save_tse_csv(twcode, period, interval, target):
    import os
    import pandas as pd
    from datetime import datetime, timedelta
    
    filepath = os.path.join(target, f"{twcode}.csv")
    
    try:
        # Check if file exists
        if os.path.exists(filepath):
            # Read existing data with single line header
            existing_df = pd.read_csv(filepath, index_col=0, header=0)
            # Clean up any whitespace in column names
            existing_df.columns = [col.strip() for col in existing_df.columns]
            # Convert index to datetime
            existing_df.index = pd.to_datetime(existing_df.index, format='%Y-%m-%d')
            last_date = existing_df.index[-1].date()
            today = datetime.now().date()
            
            # If we already have today's data, no need to download
            if last_date >= today:
                print(f"{twcode}: Data is up to date until {last_date}")
                return
                
            # Download data from the day after last_date to today
            start_date = last_date + timedelta(days=1)
            print(f"{twcode}: Downloading new data from {start_date} to {today}")
            
            new_df = yf.download(
                tickers=twcode,
                start=start_date,
                end=today + timedelta(days=1),  # include today
                interval=interval,
                prepost=False,
                repair=True
            )
            
            if new_df.empty:
                print(f"{twcode}: No new data available")
                return
                
            # Combine with existing data and remove duplicates
            combined_df = pd.concat([existing_df, new_df])
            combined_df = combined_df[~combined_df.index.duplicated(keep='last')]
            combined_df.sort_index(inplace=True)
            combined_df.to_csv(filepath)
            print(f"{twcode}: Successfully updated data to {combined_df.index[-1].date()}")
            
        else:
            # If file doesn't exist, download full history
            print(f"{twcode}: No existing data found, downloading full history")
            df = yf.download(
                tickers=twcode,
                period=period,
                interval=interval,
                prepost=False,
                repair=True
            )
            
            if not df.empty:
                # Create directory if it doesn't exist
                os.makedirs(os.path.dirname(filepath), exist_ok=True)
                # Save with single line header
                with open(filepath, 'w') as f:
                    # Write the header
                    f.write('Price,Close,High,Low,Open,Repaired?,Volume\n')
                # Append the data without header
                df.to_csv(filepath, mode='a', header=False, index_label='Date')
                print(f"{twcode}: Successfully downloaded data to {filepath}")
            
    except Exception as e:
        print(f'Error processing {twcode}: {str(e)}')
        return None

def main(code_file, dist, dist_bt):
    df = pd.read_csv(code_file, dtype={'code': str}, header=0)
    df.apply(lambda x: do_save(x['code'], x['cname'], dist, dist_bt), axis=1)

if __name__ == '__main__':
    if len(sys.argv) > 3:
        code_file = sys.argv[1]
        dist = sys.argv[2]
        dist_bt = sys.argv[3]
    else:
        code_file = 'data/us_stocks.csv'
        dist = 'data/us/'
        dist_bt = 'data/us_bt/'

    main(code_file, dist, dist_bt)