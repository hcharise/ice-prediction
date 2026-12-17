import json
import pandas as pd
import re

def split_depth(depth):
    depth = depth.strip()
    if not depth:
        return "", "", ""

    note = depth_min = depth_max = ""

    # just a note, no depth (ex. skim)
    if not re.search(r"[0-9]", depth):
        note = depth
        depth_min = depth_max = ""
    # range w/ text (ex. 10-12" edges soft, 10-12 use a spud)
    elif re.search(r"[0-9]+”* *- *[0-9]+ *”*\D", depth):
        depth_min, depth_max = re.split(r"-", depth, maxsplit=1)
        depth_max, note = re.split(r"\D", depth_max, maxsplit=1)
        depth_min = re.split(r"”", depth_min)[0]
        depth_max = re.split(r"”", depth_max)[0]
    # range w/o text (ex. 10-12", 10-12, 10 " - 12 ")
    elif re.fullmatch(r"[0-9]+”* *- *[0-9]+ *”*", depth):
        depth_min, depth_max = re.split(r"-", depth, maxsplit=1)
        depth_min = re.split(r"”", depth_min)[0]
        depth_max = re.split(r"”", depth_max)[0]
    # single number w/ text (ex. 10 soft in spots, 10" 1-10)
    elif re.search(r"\s*[0-9]+\s*”*\s*\D", depth):
        depth, note = re.split(r"\D", depth, maxsplit=1)
        depth_min = depth_max = depth
    # single number w/o text (ex. 10, 10",  10 " ,  10")
    elif re.fullmatch(r"\s*[0-9]+\s*”*\s*", depth):
        depth_min = depth_max = re.split(r"”", depth)[0]

    return depth_min.strip(), depth_max.strip(), note.strip()


def split_report(line, header = None):
    # If text has a header, use that as the lake and get sublocation/depth from current line
    if header:
        sublocation, depth = re.split('-', line, maxsplit=1)
        lake = header
    # Otherwise, use lake from current line and leave sublocation empty
    else:
        lake, depth = re.split('-', line, maxsplit=1)
        sublocation = ""

    # Split depth
    depth_min, depth_max, note = split_depth(depth)

    return {"ORIGINAL": line,
            "LAKE": lake.strip(),
            "SUBLOCATION": sublocation.strip(),
            "DATE": df_posts_cleaned.loc[i,'timestamp'],
            "DEPTH_MIN": depth_min,
            "DEPTH_MAX": depth_max,
            "NOTES": note}
    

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
            # Log this line as a report (with header)
            this_post_reports.append(split_report(line, header))
        elif is_report:
            # Log this line as a report (no header)
            this_post_reports.append(split_report(line))
            # Save lake as header for possible sublocation on following line(s)
            header = re.split(r"-(?:\s|$)|\s-(?=\d)", line, maxsplit=1)[0].strip()
        elif not is_indented:
            # No report, but save lake as header for sublocation on following line(s)
            header = line.strip()
        else:
            if this_post_reports:
                this_post_reports[-1]["NOTES"] += " " + line.strip()
    #break
    
    post_reports.extend(this_post_reports)

# Convert data to dataframe and put into CSV
df_post_reports = pd.DataFrame(post_reports)
df_post_reports.to_csv("data/processed/post_reports.csv", index=False)