import json
import pandas as pd

with open("data/raw/facebook_posts.json") as p:
    posts = json.load(p)

df_posts = pd.DataFrame(posts)

# Explore text from each post to determine which arer weekly updates
df_posts['char_count'] = df_posts['text'].str.len()

df_posts['line_count'] = df_posts['text'].str.count('\n')

def count_report_rows(text):
    lines = text.splitlines()

    return sum(1 for line in lines if "-" in line)

df_posts['report_line_count'] = df_posts['text'].apply(count_report_rows)

df_posts['report_line_rate'] = df_posts['report_line_count'] / df_posts['line_count']

print(df_posts[['post_index', 'char_count', 'line_count', 'report_line_count', 'report_line_rate']])
