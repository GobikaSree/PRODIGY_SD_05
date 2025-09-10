import requests
from bs4 import BeautifulSoup
import csv

url = "http://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, 'html.parser')

books = soup.find_all('article', class_='product_pod')

data = []
for book in books:
    name = book.h3.a['title']
    price = book.find('p', class_='price_color').text
    rating = book.find('p')['class'][1]  # Example: 'star-rating Three'
    data.append([name, price, rating])

# Write to CSV
with open('products.csv', 'w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(['Name', 'Price', 'Rating'])
    writer.writerows(data)

print("Scraping complete! Data saved to products.csv")
