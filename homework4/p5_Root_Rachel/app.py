import csv
import re
from datetime import datetime
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for


app = Flask(__name__)
app.secret_key = "replace-this-with-a-random-secret-key"

BASE_DIRECTORY = Path(__file__).resolve().parent
COMMENTS_FILE = BASE_DIRECTORY / "comments.csv"
CSV_FIELDS = ["author", "date_time", "comment", "hashtags"]
RECENT_POST_PREVIEW = [
    {
        "author": "Jordan",
        "date_time": "2026-12-08 16:45:00",
        "comment": "That was a great game last night!",
        "hashtags": "#Basketball #GameNight",
    },
    {
        "author": "Casey",
        "date_time": "2026-12-08 15:20:00",
        "comment": "Getting ready for the weekend matchup.",
        "hashtags": "#NBA #Weekend",
    },
    {
        "author": "Taylor",
        "date_time": "2026-12-08 13:10:00",
        "comment": "Who do you think will win the next game?",
        "hashtags": "#Sports #Predictions",
    },
]


def read_comments():
    if not COMMENTS_FILE.exists():
        return []

    with COMMENTS_FILE.open("r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_comment(author, comment, hashtags):
    file_exists = COMMENTS_FILE.exists()

    with COMMENTS_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)

        if not file_exists:
            writer.writeheader()

        writer.writerow({
            "author": author,
            "date_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "comment": comment,
            "hashtags": " ".join(hashtags),
        })


def find_hashtags(comment, entered_hashtags):
    hashtag_text = f"{comment} {entered_hashtags}"
    matches = re.findall(r"#[A-Za-z0-9_]+", hashtag_text)

    hashtags = []
    for hashtag in matches:
        if hashtag not in hashtags:
            hashtags.append(hashtag)

    return hashtags


def search_comments(author_query, search_items):
    results = [
        {**item, "is_sample": False}
        for item in read_comments()
    ]
    results.extend(
        {**item, "is_sample": True}
        for item in RECENT_POST_PREVIEW
    )

    if author_query:
        author_text = author_query.casefold()
        results = [
            item for item in results
            if author_text in item["author"].casefold()
        ]

    for search_item in search_items:
        search_text = search_item.casefold()
        results = [
            item for item in results
            if search_text in item["comment"].casefold()
            or search_text in item["hashtags"].casefold()
        ]

    return results


@app.route("/", methods=["GET", "POST"])
def comment_board():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        comment = request.form.get("comment", "").strip()
        entered_hashtags = request.form.get("hashtags", "").strip()

        if name:
            session["name"] = name

        author = session.get("name", "Anonymous")

        if comment:
            hashtags = find_hashtags(comment, entered_hashtags)
            save_comment(author, comment, hashtags)

        return redirect(url_for("comment_board"))

    return render_template(
        "comment_board.html",
        name=session.get("name", ""),
        comments=read_comments(),
        recent_posts=RECENT_POST_PREVIEW,
        submitter_name="Rachel Root",
    )


@app.route("/search")
def search_page():
    author_query = request.args.get("author", "").strip()
    search_items_text = request.args.get("items", "").strip()
    search_items = [
        item for item in re.split(r"[\s,]+", search_items_text) if item
    ]
    results = search_comments(author_query, search_items)

    return render_template(
        "search_results.html",
        author_query=author_query,
        search_items_text=search_items_text,
        comments=results,
        has_search=bool(author_query or search_items),
        submitter_name="Rachel Root",
    )


if __name__ == "__main__":
    app.run(debug=True)
