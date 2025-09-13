import csv
import requests
from dotenv import load_dotenv
import os
import time
load_dotenv()

api_key = os.getenv("POLYGON_API_KEY")
limit = 1000

url = f"https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit={limit}&sort=ticker&apiKey={api_key}"



response = requests.get(url)
data = response.json()
tickers = []
print(data)

#print(data.get('results'))

for ticker in data['results']:
    tickers.append(ticker)


#getting all the tickers
while 'next_url' in data:
    response = requests.get(data['next_url'] + '&apiKey=' + api_key)
    data = response.json()
    time.sleep(10) #To avoid rate limiting error
    for ticker in data['results']:
        tickers.append(ticker)
    
#example_ticker for key retrival purpose
example_ticker = {
    'ticker': 'BApA', 
    'name': 'The Boeing Company Depositary Shares, each representing a 1/20th interest in a share of 6.00% Series A Mandatory Convertible Preferred Stock, par value $1.00', 
    'market': 'stocks', 
    'locale': 'us', 
    'primary_exchange': 'XNYS', 
    'type': 'SP', 
    'active': True, 
    'currency_name': 'usd', 
    'cik': '0000012927', 
    'last_updated_utc': '2025-09-13T06:11:08.182887662Z'
}


#next step would be taking the values from the list and put it as csv
filename = 'tickers.csv'
fieldnames = list(example_ticker.keys())
with open("tickers.csv", 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=fieldnames) #We are using DictWriter since source data is in dict format
    writer.writeheader()

    for t in tickers:
        row = {key: t.get(key, '')  for key in fieldnames}
        writer.writerow(row)
    print(f"Written {len(tickers)} to the file {filename}")
