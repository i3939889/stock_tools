#!/bin/bash

# Activate the virtual environment
source venv/bin/activate

# Run the update scripts
python update_price.py 'data/us_stocks.csv' 'data/us/' 'data/us_bt/'
python update_ta.py 'data/us_bt'  
python update_signal.py 'data/us_bt' 'us_'

# Deactivate the virtual environment
deactivate