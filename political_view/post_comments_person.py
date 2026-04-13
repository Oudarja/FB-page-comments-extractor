# import requests


# dhaka_candidates = [
#     {"Team": "BNP", "Location": "Dhaka-1", "Name": "Khandaker Abu Ashfaq"},
#     {"Team": "BNP", "Location": "Dhaka-2", "Name": "Amanullah Aman"},
#     {"Team": "Jamaat-e-Islami", "Location": "Dhaka-2", "Name": "Abdul Haque"},
#     {"Team": "BNP", "Location": "Dhaka-3", "Name": "Goyeshwar Chandra Roy"},
#     {"Team": "BNP", "Location": "Dhaka-4", "Name": "Tanvir Ahmed Robin"},
#     {"Team": "BNP", "Location": "Dhaka-5", "Name": "Nabiullah Nabi"},
#     {"Team": "BNP", "Location": "Dhaka-6", "Name": "Ishraque Hossain"},
#     {"Team": "BNP", "Location": "Dhaka-8", "Name": "Mirza Abbas"},
#     {"Team": "NCP", "Location": "Dhaka-8", "Name": "Nasiruddin Patwary"},
#     {"Team": "BNP", "Location": "Dhaka-11", "Name": "MA Qaiyum"},
#     {"Team": "NCP", "Location": "Dhaka-11", "Name": "Nahid Islam"},
#     {"Team": "BNP", "Location": "Dhaka-12", "Name": "Saiful Alam Nirob"},
#     {"Team": "BNP", "Location": "Dhaka-14", "Name": "Sanjida Islam Tuli"},
#     {"Team": "BNP", "Location": "Dhaka-15", "Name": "Safiqul Islam Khan"},
#     {"Team": "Jamaat-e-Islami", "Location": "Dhaka-15", "Name": "Dr. Shafiqur Rahman"},
#     {"Team": "BNP", "Location": "Dhaka-16", "Name": "Aminul Haq"},
#     {"Team": "NCP", "Location": "Dhaka-18", "Name": "Ariful Islam Adib"},
#     {"Team": "BNP", "Location": "Dhaka-19", "Name": "Dewan Mohammad Salauddin"}
# ]

import requests
import json

dhaka_candidates = [
    {"Team": "Jamaat-e-Islami", "Location": "Dhaka-2", "Name": "Abdul Haque"},
    {"Team": "BNP", "Location": "Dhaka-8", "Name": "Mirza Abbas"},
    {"Team": "NCP", "Location": "Dhaka-8", "Name": "Nasiruddin Patwary"},
    {"Team": "NCP", "Location": "Dhaka-11", "Name": "Nahid Islam"},
    {"Team": "BNP", "Location": "Dhaka-12", "Name": "Saiful Alam Nirob"},
    {"Team": "Jamaat-e-Islami", "Location": "Dhaka-15", "Name": "Dr. Shafiqur Rahman"},
]

posts_info = []
# max_posts_per_candidate = 50

for elem in dhaka_candidates:

    url = "https://facebook-scraper-api4.p.rapidapi.com/fetch_search_posts"

    headers = {
        "x-rapidapi-key": "68041559c7msh2d3c4ea9616c71bp150d89jsn8791e021015f",
        "x-rapidapi-host": "facebook-scraper-api4.p.rapidapi.com"
    }

    querystring = {
        "query": elem["Name"],
        "location_uid": "0",
        "start_time": "2026-01-01",
        "end_time": "2026-02-01"
    }

    response = requests.get(url, headers=headers, params=querystring)
    data = response.json()
    
    post_items = data.get('data', {}).get('items', [])

    # print(post_items)

    for item in post_items:
        basic_info = item.get('basic_info', {})
        feedback = item.get('feedback_details', {})

        # Initialize reactions
        reactions = {r: 0 for r in ["reaction_like", "reaction_love", "reaction_care",
                                     "reaction_angry", "reaction_wow", "reaction_sad", "reaction_haha"]}

        # Fill reactions
        for r in feedback.get('top_reactions', []):
            r_type = r.get('reaction', '').lower()
            count = r.get('count', 0)
            if r_type == 'like':
                reactions['reaction_like'] = count
            elif r_type == 'love':
                reactions['reaction_love'] = count
            elif r_type == 'care':
                reactions['reaction_care'] = count
            elif r_type == 'angry':
                reactions['reaction_angry'] = count
            elif r_type == 'wow':
                reactions['reaction_wow'] = count
            elif r_type == 'sad':
                reactions['reaction_sad'] = count
            elif r_type == 'haha':
                reactions['reaction_haha'] = count

        # Fetch comments for the post
        url_comments = "https://facebook-scraper-api4.p.rapidapi.com/get_facebook_post_comments_details"

        query_comments = {"link": basic_info.get('url'), "post_id": basic_info.get('post_id')}

        response_comments = requests.get(url_comments, headers=headers, params=query_comments)

        comments_data = response_comments.json()

        comments_items = comments_data.get('data', {}).get('comments', [])

        # Extract comment texts
        for comment in comments_items:
            text = comment.get('comment_text')
            # print(text)

            if text:
                post_info = {
                    "Party": elem["Team"],
                    "Location": elem["Location"],
                    "post_id": basic_info.get('post_id'),
                    "post_link": basic_info.get('url'),
                    "post": basic_info.get('post_text'),
                    **reactions,
                    "comments": text
                }
                posts_info.append(post_info)
                print(post_info)

# Save as JSON
with open("post_comments_dhaka_feb_2026_final.json", "w", encoding="utf-8") as f:
    json.dump(posts_info, f, ensure_ascii=False, indent=4)
