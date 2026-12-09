import requests
from bs4 import BeautifulSoup

soup = BeautifulSoup(requests.get("https://paruluniversity.ac.in").text, "html.parser")
print("Title:", soup.title.string)
h1 = soup.find_all("h1")
print("H1 Count:", len(h1), "\nH1:", h1[0].get_text(strip=True))
print("Meta Count:", len(soup.find_all("meta")))
