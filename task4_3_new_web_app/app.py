from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

tasks = []

@app.route("/", methods=["GET", "POST"])
def index():
    global tasks

    if request.method == "POST":
        title = request.form.get("title", "").strip()
        category = request.form.get("category", "General")
        minutes = request.form.get("minutes", "0").strip()

        if title:
            tasks.append({
                "title": title,
                "category": category,
                "minutes": int(minutes or 0),
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            })

        return redirect(url_for("index"))

    total_tasks = len(tasks)
    total_minutes = sum(item["minutes"] for item in tasks)
    return render_template(
        "index.html",
        tasks=tasks,
        total_tasks=total_tasks,
        total_minutes=total_minutes,
    )

@app.route("/delete/<int:index>")
def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for("index"))

@app.route("/health")
def health():
    return {"status": "ok", "service": "task4_3_new_web_app"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
