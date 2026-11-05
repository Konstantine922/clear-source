from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_db():
    connection = sqlite3.connect("clearsource.db")
    connection.row_factory = sqlite3.Row
    return connection

@app.route("/")
def home():
    selected_topic = request.args.get("topic", "all")

    with get_db() as connection:
        topics = connection.execute(
            "SELECT * FROM topics ORDER BY topic_id"
        ).fetchall()

        query = """
            SELECT i.title, i.summary, i.url,
                   t.topic_name, s.source_name
            FROM information_items i
            JOIN topics t ON i.topic_id = t.topic_id
            JOIN sources s ON i.source_id = s.source_id
        """
        parameters = []

        if selected_topic != "all":
            query += " WHERE t.topic_id = ?"
            parameters.append(selected_topic)

        query += " ORDER BY i.item_id"

        items = connection.execute(
            query, parameters
        ).fetchall()

    return render_template(
        "index.html",
        topics=topics,
        items=items,
        selected_topic=selected_topic
    )

if __name__ == "__main__":
    app.run(debug=True)
