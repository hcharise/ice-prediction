import json
import pandas as pd

with open("data/raw/facebook_posts.json") as p:
    posts = json.load(p)

df_posts = pd.DataFrame(posts)

print(df_posts.head())
print(df_posts.columns)
print(df_posts["text"].iloc[0])