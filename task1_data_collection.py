import time
from time import sleep
import requests
import pandas as pd
import numpy as np

headers={"User-Agent": "TrendPulse/1.0"}
full_data=[]

#given url to fetch topstories
url=f"https://hacker-news.firebaseio.com/v0/topstories.json"
response=requests.get(url, headers=headers)
#checking the url status
if response.status_code == 200:
    ids=response.json()
    for id in ids[:500]:  # first 500 stories 
        each_url=f"https://hacker-news.firebaseio.com/v0/item/{id}.json"
        response=requests.get(each_url,headers=headers)
        if response.status_code == 200:
            data=response.json()
            if data:
                full_data.append(data)
        else:
            print(f"Error to fetch data, moving on..")
    time.sleep(2) # time for gapping between each story

else:
      print(f"Error, Try again later !")


df = pd.DataFrame(full_data)
