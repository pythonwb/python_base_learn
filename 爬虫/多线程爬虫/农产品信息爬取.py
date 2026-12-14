import requests
from bs4 import BeautifulSoup
import pandas as pd

url = 'https://nyncj.km.gov.cn/c/2024-07-24/4881913.shtml'

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36'
}

response = requests.get(url, headers=headers)
html_content = response.text
print(html_content)
