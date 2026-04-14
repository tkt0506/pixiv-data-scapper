import requests
import json
import time
from datetime import datetime, timedelta

def count_novel_tags(date_str, target_tags):
    content_type = "novel"

    if content_type == "all":
        path = "ranking"
    else:
        path = f"ranking/{content_type}"

    url = f"https://www.pixiv.net/ajax/{path}?mode=daily&date={date_str}&lang=en"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        ranking_data = data.get('body', {}).get('display_a', []).get('rank_a')
        if isinstance(ranking_data, dict):
            novels = [ranking_data[k] for k in sorted(ranking_data.keys(), key=int)]
        else:
            novels = ranking_data
        
        match_count = 0
        
        cur = 1
        tot = 0
        for entry in novels:
            tags = entry.get('tag_a', [])
            is_match = any(t in tags for t in target_tags)
            if is_match:
                match_count += 1
                tot += cur
                title = entry.get('title')
            cur += 1

        if(match_count == 0):
            print(f"{date_str}, 0, 50")
        else:
            print(f"{date_str}, {match_count}, {tot/match_count}")

        return match_count

    except Exception as e:
        print(f"Error fetching data: {e}")
        return None
    

def get_ranking_range(start_date, end_date, tags):
    """
    Manager function: Loops through dates and calls count_novel_tags.
    """
    start_dt = datetime.strptime(start_date, "%Y%m%d")
    end_dt = datetime.strptime(end_date, "%Y%m%d")
    
    current_dt = start_dt
    results = {}

    print(f"--- Querying Pixiv Novel Rankings ---")
    print(f"Tags: {tags}")
    print("-" * 40)

    while current_dt <= end_dt:
        date_str = current_dt.strftime("%Y%m%d")
        count_novel_tags(date_str, tags)
        current_dt += timedelta(days=1)
        time.sleep(0.5) 

    print("-" * 40)
    print("Processing Complete.")
    return results

# --- Configuration ---
START_DATE = "20260122"
END_DATE   = "20260414"
MY_TAGS = ["超かぐや姫!", "酒寄彩葉", "かぐいろ", "いろかぐ", "かぐや(超かぐや姫!)"]

get_ranking_range(START_DATE, END_DATE, MY_TAGS)
