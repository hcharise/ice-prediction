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

print(df_posts_cleaned)

# For each post, parse lake data
# PUT IN FOR LOOP EVENTUALLY

for i in range(1,4):
    print("POST ", i)
    post_text = df_posts_cleaned.loc[i,'text']

    lines = post_text.splitlines()
    header = ""
    
    for line in lines:
        is_indented = line != line.lstrip()
        is_report = re.search(r"-(?:\s|$)", line)

        if is_indented and is_report:
            line = header + " | " + line.lstrip()
            print("INDENT: ", line)
        elif is_report:
            print("REPORT: ", line)
            header = line.partition('-')[0].strip()
        elif not is_indented:
            print("HEADER: ", line)
            header = line.strip()
        else:
            print("OTHER: ", line)
    break


'''
print(lines[0])
lake = lines[0].partition('-')
print(lake)
'''



