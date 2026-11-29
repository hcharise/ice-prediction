import json
import pandas as pd

with open("data/raw/facebook_posts.json") as p:
    posts = json.load(p)

df_posts = pd.DataFrame(posts)

# Cleaned posts dataframe with only weekly updates (based on number of lines with "-")
df_posts['line_count'] = df_posts['text'].str.count('\n')
df_posts_cleaned = df_posts[df_posts["line_count"] > 10].copy()

print(df_posts_cleaned)