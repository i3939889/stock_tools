#!/bin/bash

# Activate the virtual environment
source venv/bin/activate

# Run the update scripts
python update_price.py 'data/tse_etfs.csv' 'data/tw/' 'data/tw_bt/'
python update_price.py 'data/tse_weight100.csv' 'data/tw/' 'data/tw_bt/'
python update_ta.py 'data/tw_bt' 
python update_signal.py 'data/tw_bt' 'tw_'
# python update_macd_plot.py
# python macd_bt.py

# Deactivate the virtual environment
deactivate