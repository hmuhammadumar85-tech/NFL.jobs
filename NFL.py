import requests
from bs4 import BeautifulSoup
import pandas as pd

# Get the HTML content
url = 'https://www.nfl.com/standings/league/2019/reg/'
page = requests.get(url)
soup = BeautifulSoup(page.text, 'lxml')

# Try to find the table
table = soup.find('table', {'summary': 'Standings - Detailed View'})

if not table:
    print("⚠️ Table not found. The page structure may have changed.")
    exit()

# Extract headers
headers = []
for i in table.find_all('th'):
    title = i.text.strip()
    headers.append(title)

# Create DataFrame
df = pd.DataFrame(columns=headers)

# Extract rows
for row in table.find_all('tr')[1:]:
    try:
        first_td = row.find_all('td')[0].find('div', class_='d3-o-club-fullname').text.strip()
        data = row.find_all('td')[1:]
        row_data = [td.text.strip() for td in data]
        row_data.insert(0, first_td)
        df.loc[len(df)] = row_data
    except Exception as e:
        print("Skipping row due to error:", e)

# Output result
print(df)

# Optional: Save to CSV
df.to_csv("nfl_standings_2019.csv", index=False)
print("✅ Data saved to nfl_standings_2019.csv")
