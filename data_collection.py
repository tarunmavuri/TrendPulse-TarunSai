import time
from time import sleep
import requests
import pandas as pd
import numpy as np
import datetime
import os
from datetime import datetime
import json

headers = {"User-Agent": "TrendPulse/1.0"}
full_data = []

category_keywords = {
    'technology':    ['AI', 'software', 'tech', 'code', 'computer', 'data', 'cloud', 'API', 'GPU', 'LLM'],
    'worldnews':     ['war', 'government', 'country', 'president', 'election', 'climate', 'attack', 'global'],
    'sports':        ['NFL', 'NBA', 'FIFA', 'sport', 'game', 'team', 'player', 'league', 'championship'],
    'science':       ['research', 'study', 'space', 'physics', 'biology', 'discovery', 'NASA', 'genome'],
    'entertainment': ['movie', 'film', 'music', 'Netflix', 'game', 'book', 'show', 'award', 'streaming']
}

category_reqdlist = {
    'technology':    [],
    'worldnews':     [],
    'sports':        [],
    'science':       [],
    'entertainment': []
}

#checking for title
def get_category(title):
    if not title:
        return None
    for category, words in category_keywords.items():
        for word in words:
            if word.lower() in title.lower():
                return category
    return None

# Fetch the top news
feeds = ['topstories','newstories','beststories']
ids = []

for feed in feeds:
    url = f"https://hacker-news.firebaseio.com/v0/{feed}.json"
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        ids += response.json()
    else:
        print(f"Failed to fetch {feed} data, moving on...")

ids = list(set(ids))                    # remove duplicates
print(f"Total IDs to search: {len(ids)}")

for id in ids:
    # stop after getting 25 stories
    if all(len(stories) >= 25 for stories in category_reqdlist.values()):
        print("All categories full, stopping early!")
        break
    each_url = f"https://hacker-news.firebaseio.com/v0/item/{id}.json"
    response = requests.get(each_url, headers=headers)
    if response.status_code == 200:
        data = response.json()
        if data:
            title = data.get('title')
            category = get_category(title)
            if category is None:
                continue
            for cat,stories in category_reqdlist.items():
                if cat == category and len(stories) < 25:
                    stories.append({
                        'post_id':      data.get('id'),
                        'title':        data.get('title'),
                        'category':     category,
                        'score':        data.get('score'),
                        'num_comments': data.get('descendants'),
                        'author':       data.get('by'),
                        'collected_at': datetime.now().isoformat()
                    })
                    break
    else:
        print(f"Error to fetch data, moving on..")
        continue

time.sleep(2)

# Combine all required things
for cat, stories in category_reqdlist.items():
    for story in stories:
        full_data.append(story)

# Save to JSON
os.makedirs("data", exist_ok=True)
filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
with open(filename, "w") as f:
    json.dump(full_data, f, indent=2)

print(f"Total stories collected: {len(full_data)}")
print(f"Saved to: {filename}")

for cat, stories in category_reqdlist.items():
    print(f"  {cat}: {len(stories)} stories")

df = pd.DataFrame(full_data)
print(df.head(n=20))
