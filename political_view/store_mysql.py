# this script is for storing to mysql

import json
import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()  # loads variables from .env into os.environ

# -------------------
# READ JSON FILE
# -------------------

with open("post_comments_dhaka_feb_2026_final.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print(f"Loaded {len(data)} records")

# -------------------
# MYSQL CONNECTION
# -------------------

password=os.getenv("password")

conn = mysql.connector.connect(
    host="localhost",
    user="root",        
    password=password,
    database="FB_project"
)

cursor = conn.cursor()

# -------------------
# INSERT QUERY
# -------------------

insert_query = """
INSERT INTO Fb_post_comments
(Team, location, Post, Comments,
 reaction_love, reaction_care, reaction_like,
 reaction_angry, reaction_wow, reaction_sad, reaction_haha,post_id)
VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
"""

insert_query1="""
INSERT IGNORE INTO FB_post
(post_id, Post)
VALUES (%s, %s)
"""


# -------------------
# INSERT LOOP
# -------------------
for row in data:
    post_text = row.get("post") or ""   # replace None with empty string

    values = (
        row.get("Party"),
        row.get("Location"),
        post_text,
        row.get("comments"),
        row.get("reaction_love", 0),
        row.get("reaction_care", 0),
        row.get("reaction_like", 0),
        row.get("reaction_angry", 0),
        row.get("reaction_wow", 0),
        row.get("reaction_sad", 0),
        row.get("reaction_haha", 0),
        row.get("post_id"),
    )
    post_id = row.get("post_id")

    if post_id:  # make sure it's not None
        cursor.execute(insert_query1, (post_id, post_text))

    cursor.execute(insert_query, values)


# commit changes
conn.commit()

print("Inserted successfully!")

cursor.close()
conn.close()
