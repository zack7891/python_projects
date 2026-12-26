from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

page = requests.get('https://www.evomotorsusa.com/buy-cars-in-seffner-fl')

soup = BeautifulSoup(page.text, 'html.parser')

car_inventory = soup.find(class_='inventory-item_description_inner js-description-inner')
if car_inventory is None:
    raise SystemExit("Inventory block not found on the page (the site layout may have changed)")

car_inventory_list = car_inventory.find_all("a", href=True)


for cars in car_inventory_list:
    names = cars.get_text(strip=True)
    links = urljoin(page.url, cars['href'])
    print(names)
    print(links)
