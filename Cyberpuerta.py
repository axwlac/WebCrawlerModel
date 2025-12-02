import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

base_url = 'https://www.cyberpuerta.mx/Computadoras/Laptops/{}/'
NUM_PAGES = 50
productos = []

for page in range(1, NUM_PAGES + 1):
    url = base_url.format(page)
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
    print(url)
    response = requests.get(url, headers=headers)
    
    soup = BeautifulSoup(response.text, 'html.parser')
    # print(response.status_code)
    items = soup.find_all('div', class_='emproduct_right')
    for item in items:
        # print(item)
        
        try:
            title_tag = item.find('a')
            price_tag = item.find('label', class_='price')
            link_tag = item.find('a')
            title = title_tag.get_text().strip() if title_tag else None
            price = price_tag.get_text().replace(",", "").strip().replace("$", "") if price_tag else None
            link = link_tag['href'] if link_tag else None

            features = item.find('ul')#.find('div', class_='emproduct_right_attribute')
            title_class = features.find_all('span', class_='title')
            content_class = features.find_all('span', class_='content')
            # print(len(title_class), len(content_class))
            dFeatures = {}
            for idx, element in enumerate(title_class):
                key = element.get_text()
                val = content_class[idx].get_text()
                # print(key, val)
                dFeatures[key] = val
            # print(dFeatures)

            if title and price:
                dFeatures['nombre'] =  title
                dFeatures['precio'] =  price
                dFeatures['link'] =  link
                productos.append(dFeatures)
            
        except Exception as e:
            print(f"Error al parsear un producto: {e}")
        time.sleep(1)

df = pd.DataFrame(productos)
df.to_csv('laptopsCiberPuerta2.csv', index=False)