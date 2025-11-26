import requests
import pandas
from bs4 import BeautifulSoup

response=requests.get("https://www.bikewale.com/royalenfield-bikes/")
# print(response)

soup=BeautifulSoup(response.content,'html.parser')
# print(soup)

bikenames=soup.find_all('h3',class_="o-jjpuv o-cVMLxW o-mHabQ o-fzpibK")
bikename=[]
for i in bikenames[0:11]:
    d=i.text
    bikename.append(d)
print(bikename)

features=soup.find_all('div',class_="o-bqHweY onOEBQ o-bNxxEB o-fzpihx")
feature=[]
for i in features[0:11]:
    d=i.get_text()
    feature.append(d)
print(feature)

# prices=soup.find_all('span',class_="o-cJrNdO o-byFsZJ o-bkmzIL o-bVSleT")
# price=[]
# for i in prices[0:11]:
#     d=i.get_text()  
#     price.append(d)
# print(price)

ratings=soup.find_all('p',class_="o-frVjwE o-bdcqVx o-cVMLxW o-cKuOoN o-lIIwF o-cJrNdO")
rate=[]
for i in ratings[0:11]:
    d=i.get_text()
    rate.append(d)
print(rate)   

# bikeimages=soup.find_all('img',class_="o-bXKmQE o-cgkaRG o-cQfblS o-bNxxEB o-pGqQl o-wBtSi o-bwUciP o-btTZkL o-bfyaNx o-eAZqQI ")
# bikeimage=[]
# for i in bikeimages[0:11]:
#     d="https://www.bikewale.com"+i['src']
#     bikeimage.append(d)
# print(bikeimage)

data={"BIKENAMES":pandas.Series(bikename),
      "FEATURES":pandas.Series(feature),
      "RATINGS":pandas.Series(rate)  }
df=pandas.DataFrame(data)
print(df)
df.to_csv("bikewale.csv")


