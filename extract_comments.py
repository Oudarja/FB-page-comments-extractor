from dotenv import load_dotenv
import requests
import json
import time
import os
from make_comment import generate_comments

# Load .env file
load_dotenv()

# --- CONFIG ---
PAGE_ID = os.getenv("PAGE_ID")               # Replace with your Page ID
PAGE_ACCESS_TOKEN = os.getenv("PAGE_ACCESS_TOKEN")  # Replace with your Page Access Token


OUTPUT_FILE = "page_posts_comments.json"
    
# --- FUNCTIONS ---
def get_facebook_data(url, params=None):
    """Fetch data from Facebook Graph API with pagination support"""
    if params is None:
        params = {}
    all_data = []
    while url:
        response = requests.get(url, params=params)
        if response.status_code != 200:
            print("Error:", response.status_code, response.text)
            break
        result = response.json()
        data = result.get("data", [])
        all_data.extend(data)
        # Handle pagination
        url = result.get("paging", {}).get("next")
        # Sleep to avoid rate limiting
        time.sleep(0.2)
    return all_data

# --- STEP 1: Get all posts from the Page ---
posts_url = f"https://graph.facebook.com/v17.0/{PAGE_ID}/posts"
posts_params = {
    "access_token": PAGE_ACCESS_TOKEN,
    "fields": "id,message,created_time,permalink_url"  # Add more fields if needed
}


def extract_post_text(post):
    if "message" in post and post["message"]:
        return post["message"]
    elif "story" in post and post["story"]:
        return post["story"]
    elif "description" in post and post["description"]:
        return post["description"]
    elif "caption" in post and post["caption"]:
        return post["caption"]
    else:
        return None


print("Fetching posts...")
posts = get_facebook_data(posts_url, posts_params)
print(f"Total posts fetched: {len(posts)}")

# --- STEP 2: Get all comments for each post ---
for post in posts:
    post_id = post["id"]
    comments_url = f"https://graph.facebook.com/v17.0/{post_id}/comments"
    comments_params = {
        "access_token": PAGE_ACCESS_TOKEN,
        "fields": "id,message,from,created_time"
    }
    print(f"Fetching comments for post {post_id}...")
    comments = get_facebook_data(comments_url, comments_params)
    post["comments"] = comments
    print(f"  Comments fetched: {len(comments)}")

# --- STEP 3: Save to JSON file ---
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(posts, f, ensure_ascii=False, indent=4)

print(f"All data saved to {OUTPUT_FILE}")