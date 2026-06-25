# FB Page Comments Extractor

Tools for collecting Facebook page posts and comments, generating synthetic Bangla comments for analysis or testing, and exporting the results to JSON, TXT, Excel, or MySQL.

## What's in this repo

- `extract_comments.py` - pulls posts and comments from the Facebook Graph API and saves them to `page_posts_comments.json`
- `make_comment.py` - uses Ollama to generate Bangla comments from a post and saves them to `generated_comments.json`
- `save_to_xlsx.py` - converts `generated_comments.json` into `comments_output.xlsx`
- `political_view/post_comments_person.py` - scrapes candidate-related posts/comments via RapidAPI and saves them to `political_view/post_comments_dhaka_feb_2026_final.json`
- `political_view/store_mysql.py` - inserts scraped post/comment data into MySQL

## Data flow

1. Fetch posts and comments from Facebook or RapidAPI.
2. Store the raw data in JSON.
3. Optionally generate synthetic comments with Ollama.
4. Export the results to Excel or insert them into MySQL.

## Requirements

- Python 3.9+
- `requests`
- `python-dotenv`
- `pandas`
- `openpyxl`
- `ollama`
- `mysql-connector-python` for MySQL export

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
pip install requests python-dotenv pandas openpyxl ollama mysql-connector-python
```

If you are using the Facebook Graph API, create a `.env` file in the project root with:

```env
PAGE_ID=your_facebook_page_id
PAGE_ACCESS_TOKEN=your_page_access_token
password=your_mysql_password
```

## Usage

### 1. Fetch Facebook posts and comments

Run:

```bash
python extract_comments.py
```

This will:

- fetch all posts for the configured page
- fetch comments for each post
- save the result to `page_posts_comments.json`

### 2. Generate synthetic comments with Ollama

Make sure Ollama is installed and the model is available locally:

```bash
ollama pull llama3.1:8b
```

Then run:

```bash
python make_comment.py
```

This script reads `page_posts_comments.json`, generates comments for each post, and writes:

- `generated_comments.json`
- `generated_comments.txt` if you extend the script to write it

### 3. Export generated comments to Excel

Run:

```bash
python save_to_xlsx.py
```

This reads `generated_comments.json` and writes `comments_output.xlsx`.

### 4. Scrape candidate post comments

Run:

```bash
python political_view/post_comments_person.py
```

This script queries the RapidAPI Facebook scraper endpoints and saves the combined post/comment data to:

- `political_view/post_comments_dhaka_feb_2026_final.json`

### 5. Store data in MySQL

Prepare the target database and tables, then run:

```bash
python political_view/store_mysql.py
```

This expects:

- a local MySQL server
- database `FB_project`
- tables `Fb_post_comments` and `FB_post`
- the password in `.env`

## Notes

- `make_comment.py` generates synthetic comments for analysis/testing. It does not create real user comments.
- `political_view/post_comments_person.py` currently contains a hardcoded RapidAPI key in the source file. Move that key into environment variables before sharing or committing changes.
- Facebook Graph API access depends on the permissions attached to your token.
- Large scraping jobs may hit rate limits, so the scripts include small delays.

## Output files

- `page_posts_comments.json`
- `generated_comments.json`
- `generated_comments.txt`
- `comments_output.xlsx`
- `political_view/post_comments_dhaka_feb_2026_final.json`

## License

See [`LICENSE`](LICENSE).
