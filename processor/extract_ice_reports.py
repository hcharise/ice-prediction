import json
import pandas as pd
import re

with open("data/raw/facebook_posts.json") as p:
    posts = json.load(p)

df_posts = pd.DataFrame(posts)

# Cleaned posts dataframe with only weekly updates (based on number of lines with "-")
df_posts['line_count'] = df_posts['text'].str.count('\n')
df_posts_cleaned = df_posts[df_posts["line_count"] > 10].copy()
df_posts_cleaned = df_posts_cleaned.reset_index(drop=True)

# For each post, parse lake data
post_reports = []

for i, post in df_posts_cleaned.iterrows():
    this_post_reports = []

    post_text = df_posts_cleaned.loc[i,'text']

    lines = post_text.splitlines()
    header = ""
    
    for line in lines:
        if not line.strip():
            continue

        is_indented = line != line.lstrip()
        is_report = re.search(r"-(?:\s|$)|\s-(?=\d)", line)

        if is_indented and is_report:
            line = header + " | " + line.lstrip()
            this_post_reports.append({"Text": line, "Date": df_posts_cleaned.loc[i,'timestamp'], "Notes": ""})
        elif is_report:
            header = re.split(r"-(?:\s|$)|\s-(?=\d)", line, maxsplit=1)[0].strip()
            this_post_reports.append({"Text": line, "Date": df_posts_cleaned.loc[i,'timestamp'], "Notes": ""})
        elif not is_indented:
            header = line.strip()
        else:
            if this_post_reports:
                this_post_reports[-1]["Notes"] += " " + line.strip()
    
    post_reports.extend(this_post_reports)

df_post_reports = pd.DataFrame(post_reports)
print(df_post_reports)

'''
print(lines[0])
lake = lines[0].partition('-')
print(lake)
'''



