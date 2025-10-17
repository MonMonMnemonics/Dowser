import os, httpx
from urlRepo import getStockUrl

if __name__ == '__main__':
    if not os.path.exists('data'):
        os.makedirs('data')

    url = getStockUrl()

    stock_data_req = httpx.get(url)
    raise Exception(stock_data_req.status_code)
    if stock_data_req.status_code == 200:
        print(stock_data_req.json())