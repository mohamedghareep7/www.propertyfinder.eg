import requests
from bs4 import BeautifulSoup
import csv

all_ads = []

for pages in range (1,6):
    url = f"https://www.propertyfinder.eg/en/buy/properties-for-sale.html?page={pages}"
    print("👉👉👉 page :" , pages)
    respond = requests.get(url)
    # print(respond)
    soup = BeautifulSoup(respond.text , "html.parser")
    # print(soup)

    container = soup.find_all("article" , {"data-testid":"property-card"})

    for items in container:
        discription = items.find("h3" , class_="styles-module_content__title__maprN").text
        print("discription :" , discription)

        price = items.find("div" , class_="styles-module_content__price__BeWpj").text
        print("price :" , price)

        try:
            area = items.find("p" , {"data-testid" : "property-card-spec-area"}).text
            print(area)
        except:
            area = "no information about area"
            print(area)

        try:
            bedroom = items.find("p" , {"data-testid" : "property-card-spec-bedroom"}).text
            print("bedroom :" , bedroom)
        except:
            bedroom = "no information"
            print("bedroom :" , bedroom)

        try:
            bathroom = items.find("p" , {"data-testid" : "property-card-spec-bathroom"}).text
            print("bathroom :" , bathroom)
        except:
            bathroom = "no information"
            print("bathroom :" , bathroom)

        try:
            location = items.find("p" , class_="styles-module_location--revamp__text__6Pt-W").text
            print("location :" , location)        
        except:
            location = "no information about location"
            print("location :" , location) 

        try:
            Property_Type = items.find("p" , {"data-testid" : "property-card-spec-propertyType"}).text
            print("Property_Type :" , Property_Type) 
        except:
            Property_Type = "no Property_Type found"
            print("Property_Type :" , Property_Type)

        try:
            Advertiser_Name = items.find("h3" , class_="styles-module_agent-info__name__6J1tN").text
            print("Advertiser Name :" , Advertiser_Name)    
        except:
            Advertiser_Name = "no Advertiser Name found"
            print("Advertiser Name :" , Advertiser_Name) 

        try:
            ad_link = items.find("a" , class_="link-module_link__TaDrq styles_desktop_gallery-item-wrapper__OW7RH")["href"]
            print("ad_link :" , ad_link) 
        except:
            ad_link = "no ad link found"
            print("ad_link :" , ad_link) 

        try:
            ad_image = items.find("img" , {"elementtiming" : "property-card-gallery:image:picture"})["src"]
            print("ad_image :" , ad_image) 
        except:
            ad_image = "no ad image found"
            print("ad_image :" , ad_image)

        dict_ads = {
            "discription" : discription ,
            "price" : price ,
            "area" : area ,
            "bedroom" : bedroom ,
            "bathroom" : bathroom ,
            "location" : location ,
            "Property_Type" : Property_Type ,
            "Advertiser_Name" : Advertiser_Name ,
            "ad_link" : ad_link ,
            "ad_image" : ad_image ,
        }
        all_ads.append(dict_ads)
        print("="*20)

header = all_ads[0].keys()
path = "all ads.csv"
with open (path , "w" , encoding="utf-8" , newline="") as file :
    writer = csv.DictWriter(file , header)
    writer.writeheader()
    writer.writerows(all_ads)

print("😁😁😁 scraping Done 😁😁😁")

