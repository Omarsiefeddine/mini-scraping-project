from bs4 import BeautifulSoup
import requests
import pandas as pd
url = "https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/151.0.0.0 Safari/537.36"
}

page = requests.get(url, headers=headers)



soup = BeautifulSoup(page.text, "html.parser")



table = soup.find('table', class_= 'wikitable')
table_headers = table.find_all('th')
cols = [header.text.strip() for header in table_headers]
df = pd.DataFrame(columns = cols)


table_rows = table.find_all('tr')
rows = [data.text.strip() for data in table_rows]
dr = pd.DataFrame(columns=rows)
print(dr)

header_row = table.find('tr')

if header_row.find_all('th'):
    headers = [th.text.strip() for th in header_row.find_all('th')]
else:
    headers = [td.text.strip() for td in header_row.find_all('td')] #If I can't find <th>, I'll assume the first row uses <td> instead.

# Extract data rows
data_rows = []

for tr in table.find_all('tr')[1:]:
    row_data = [td.text.strip() for td in tr.find_all(['td', 'th'])]
    if row_data:
        data_rows.append(row_data) # appened when exists


ds = pd.DataFrame(data_rows, columns = headers)
ds.to_csv('C:/Users/USER/OneDrive - Lebanese University/Documents/test/Companies.csv', index=False, encoding='utf-8')
print("Data successfully saved to scraped_data.csv!")









































