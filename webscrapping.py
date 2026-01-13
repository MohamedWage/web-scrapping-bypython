import requests
from bs4 import BeautifulSoup
from csv import writer
import os

response = requests.get('https://www.jumia.com.eg/en/mobile-phones/')
print(response)

soup = BeautifulSoup(response.text, 'html.parser')

products = soup.find_all(class_= 'prd')
file_exists = os.path.isfile('phones.csv')
with open('phones.csv','a',encoding='utf-8',newline='') as f:
    csv_writer = writer(f)
    if not file_exists:
        headers = ['title', 'src img']
        csv_writer.writerow(headers)

    for product in products:
        title = product.find(class_='name').get_text().replace('\n','')
        link = product.find(class_ = 'img-c').find('img')['data-src']
        csv_writer.writerow([title,link])