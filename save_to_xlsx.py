import json
import pandas as pd

OUTPUT_JSON = "generated_comments.json"

# Load JSON data
with open(OUTPUT_JSON, "r", encoding="utf-8") as f:
    all_comments = json.load(f)

# Prepare data for Excel
excel_data = []

for entry in all_comments:
    excel_data.append({
        "Id": entry["post_id"],
        "post": entry["post_message"],
        "comment": entry["comment"],
        "status": entry["status"]  # 0 for Not Done, 1 for Done
    })

# Convert to DataFrame
df = pd.DataFrame(excel_data)

# Convert 0/1 to "Not Done"/"Done"
df["status"] = df["status"].map({0: "Not Done", 1: "Done"})

# Save to Excel (remove encoding argument)
excel_file = "comments_output.xlsx"
df.to_excel(excel_file, index=False)

print(f"Excel file saved as {excel_file}")
