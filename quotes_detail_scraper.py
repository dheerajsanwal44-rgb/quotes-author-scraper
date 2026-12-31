import requests
from bs4 import BeautifulSoup
import csv
import time

url = "https://quotes.toscrape.com"
base_url = "https://quotes.toscrape.com"
headers = {"User-Agent": 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.81 Safari/537.36'}
page = 1
with open("quotes_data33.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    writer.writerow(["Author", "Date", "Location", "Tags", "Text", "Link", "Description"])
    while True:
        print(f"Scraping page{page}")
        try:
            r = requests.get(url, headers=headers, timeout=20)
        except Exception as e :
            print(f"error on page {page}: {e}")  
            break
        r.encoding="utf-8"
        soup = BeautifulSoup(r.text, "html.parser")
        quotes = soup.select("div.quote")
        for quote in quotes:
        
            text = quote.select_one("span.text").get_text(strip=True)
            author = quote.select_one("small.author").get_text(strip=True)
            l = quote.select_one("span a")["href"]
            tags= quote.select("a.tag")
            link = base_url+l
            try:
                s = requests.get(link, headers=headers, timeout=20)
                s.encoding = "utf-8"
                sp = BeautifulSoup(s.text, "html.parser")
                date = sp.select_one("span.author-born-date").get_text(strip=True)
                location = sp.select_one("span.author-born-location").get_text(strip=True)
                description = sp.select_one("div.author-description").get_text(strip=True)
            except Exception as e:
                print(f"error on link {link}:{e}")
                continue
                
            tag_lst = []
            for tag in tags:
                tag_lst.append(tag.get_text(strip=True))    
            t = ", ".join(tag_lst)
            print(text)
            print(author)
            print(date)
            print(location)
            print(t)
            print(link)
            print(description)
            print("-"* 40)
            writer.writerow([author, date, location, t, text, link, description])
        

        nxt_btn = soup.select_one("li.next a")
        if nxt_btn !=None:
            rl = soup.select_one("li.next a")["href"]
            url =  base_url+rl
            page+=1
            time.sleep(1)
        else:
            print("game over")
            break
        
    

