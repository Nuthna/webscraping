import requests
import pandas
from bs4 import BeautifulSoup
response=requests.get("https://www.flipkart.com/search?q=iphones&otracker=search&otracker1=search&marketplace=FLIPKART&as-show=on&as=off")
#print(response)

soup=BeautifulSoup(response.content,'html.parser')
#print(soup)

names=soup.find_all('div',class_='KzDlHZ')
name=[]
#print(names)
for i in names[0:20]:
    d=i.text
    name.append(d)
print(name)

prices=soup.find_all('div',class_="Nx9bqj _4b5DiR")
price=[]
for i in prices[0:20]:
    d=i.get_text()
    price.append(d)
#print(price)

ratings=soup.find_all('div',class_='XQDdHH')
rate=[]
for i in ratings[0:20]:
    d=i.get_text()
    rate.append(float(d))
#print(rate)

reviews=soup.find_all('span',class_="Wphh3N")
rev=[]
for i in reviews[0:20]:
    d=i.get_text()
    rev.append(d)
#print(rev)

features=soup.find_all('ul',class_="G4BRas")
fea=[]
for i in features[0:20]:
    d=i.get_text()
    fea.append(d)
#print(fea)

links=soup.find_all('a',class_='CGtC98')
link=[]
for i in links[0:20]:
    d="https://www.flipkart.com"+i['href']
    link.append(d)
#print(link)

images=soup.find_all('img',class_='DByuf4')
image=[]
for i in images[0:20]:
    d=i['src']
    image.append(d)
#print(image)
#print(df)

data={"NAMES":pandas.Series(name),
      "PRICE":pandas.Series(price),
      "RATINGS":pandas.Series(rate),
      "FEATURES":pandas.Series(fea),
      "REVIEWS":pandas.Series(rev),
      "IMAGES":pandas.Series(image),
      "LINKS":pandas.Series(link)
      }
#print(data)
df=pandas.DataFrame(data)
print(df)
df.to_csv("MOBILES_data.csv")
