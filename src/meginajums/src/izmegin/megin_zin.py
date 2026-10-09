from bs4 import BeautifulSoup
import requests

def urlis(url):
    #url='https://www.lsm.lv/'
    global response
    response = requests.get(url)

    return BeautifulSoup(response.text, 'html.parser')

soup = urlis('https://www.lsm.lv/')

navigacija = soup.select(".dropdown")



print("dropdown" in response.text)
