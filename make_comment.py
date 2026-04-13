import json
import ollama
import time
import json
import time


INPUT_JSON = "page_posts_comments.json"
OUTPUT_TXT = "generated_comments.txt"
OUTPUT_JSON = "generated_comments.json"
MODEL_NAME = "llama3.1:8b"


def generate_comments(post_text, min_comments=20):
    prompt = f"""
    You are a Bangla-speaking Facebook user.

    IMPORTANT RULES (must follow):
    1. Every comment MUST be directly related to the post content.
    2. Do NOT introduce any feature, claim, price, or service that is NOT mentioned in the post.
    3. Do NOT talk about politics, religion, personal life, or unrelated topics.
    4. Comments must sound like REAL Facebook users in Bangladesh.
    5. Use simple, natural Bangla (not formal writing).
    6. Each comment must be unique and non-repetitive.

    COMMENT STYLE REQUIREMENTS:
    - At least {min_comments} comments
    - Tone distribution:
    • 50% positive (interest, appreciation, curiosity)
    • 30% semi-positive (questions, doubts, neutral feedback)
    • 20% mildly critical (price concern, demo request, comparison)
    - Comments should refer to:
    • billing
    • stock management
    • POS
    • real-time update
    • ease of use
    (ONLY if they appear in the post)

    OUTPUT FORMAT:
    - Bullet list only
    - One comment per bullet
    - Bangla only
    - No emojis
    - No explanation text

    POST CONTENT (use this as the ONLY source of truth):
    \"\"\"{post_text}\"\"\"
    """

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]

def main():
    with open(INPUT_JSON, "r", encoding="utf-8") as f: 
        posts = json.load(f)
    
    all_comments_output = []

    for idx, post in enumerate(posts[:31], start=1):  # limit to 31 posts
        if not post.get('message') or post['message'].strip() == "":
            print(f"Skipping post {idx} due to empty message.")
            continue
        
        print(f"Processing post {idx}...")
        comments_text = generate_comments(post["message"])
        
        comments_list = [
            c.strip().lstrip("- ").strip()
            for c in comments_text.split('\n')
            if c.strip()
        ]
        
        if not comments_list:
            print(f"No comments generated for post {idx}.")
            continue

        for comment in comments_list:
            all_comments_output.append({
                "post_id": idx,
                "post_message": post["message"],
                "comment": comment,
                "status": 0
            })
        
        time.sleep(1)

    with open(OUTPUT_JSON, "w", encoding="utf-8") as out:
        json.dump(all_comments_output, out, ensure_ascii=False, indent=4)

    print(f"JSON file with {len(all_comments_output)} comments saved to {OUTPUT_JSON}")



if __name__ == "__main__":
    main()