import requests
from bs4 import BeautifulSoup

def run(domain):
    url = f"https://crt.sh/?q=%25.{domain}"
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    subs = set()
    for td in soup.find_all("td"):
        text = td.get_text()
        if domain in text:
            subs.add(text.strip())
    return list(subs)