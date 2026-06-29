from flask import Flask, render_template, jsonify
import json
import os
from collections import Counter

app = Flask(__name__)

def load_jobs():
    if not os.path.exists("jobs.json"):
        return []
    with open("jobs.json", "r", encoding="utf-8") as f:
        return json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/stats")
def stats():
    jobs = load_jobs()

    if not jobs:
        return jsonify({
            "total": 0,
            "by_keyword": {},
            "top_companies": {},
            "top_tags": {},
            "by_date": {}
        })

    by_keyword = Counter(j["keyword"] for j in jobs)
    top_companies = Counter(j["company"] for j in jobs).most_common(10)
    all_tags = []
    for j in jobs:
        if j.get("tags"):
            all_tags.extend([t.strip() for t in j["tags"].split(",")])
    top_tags = Counter(all_tags).most_common(10)
    by_date = Counter(j["date_posted"] for j in jobs)
    by_date = dict(sorted(by_date.items()))

    return jsonify({
        "total": len(jobs),
        "by_keyword": dict(by_keyword),
        "top_companies": dict(top_companies),
        "top_tags": dict(top_tags),
        "by_date": by_date,
        "jobs": jobs[:50]
    })

if __name__ == "__main__":
    app.run(debug=True)
