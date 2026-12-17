import json
import pandas as pd
import re

def extract_lake_and_depth(line):
    pass
    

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
        # skip any blank lines
        if not line.strip():
            continue

        # check if the row is indented or is a lake report
        is_indented = line != line.lstrip()
        is_report = re.search(r"-(?:\s|$)|\s-(?=\d)", line)

        # handle according to indentation/etc
        if is_indented and is_report:
            ## TESTING
            sublocation, depth = re.split('-', line, maxsplit=1)
            lake = header
            this_post_reports.append({"Lake": lake.strip(), "Sublocation": sublocation.strip(), "Depth": depth.strip(), "Date": df_posts_cleaned.loc[i,'timestamp'], "Notes": ""})
        elif is_report:
            header = re.split(r"-(?:\s|$)|\s-(?=\d)", line, maxsplit=1)[0].strip()
            ## TESTING
            lake, depth = re.split('-', line, maxsplit=1)
            this_post_reports.append({"Lake": lake.strip(), "Sublocation": "", "Depth": depth.strip(), "Date": df_posts_cleaned.loc[i,'timestamp'], "Notes": ""})
        elif not is_indented:
            header = line.strip()
        else:
            if this_post_reports:
                this_post_reports[-1]["Notes"] += " " + line.strip()
    #break
    
    post_reports.extend(this_post_reports)

df_post_reports = pd.DataFrame(post_reports)
print(df_post_reports.head(50))

'''
print(lines[0])
lake = lines[0].partition('-')
print(lake)
'''



