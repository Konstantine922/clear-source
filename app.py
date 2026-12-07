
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
    search_query = request.args.get("search", "").strip()

    with get_db() as connection:

        # Get all business topics
        topics = connection.execute(
            "SELECT * FROM topics ORDER BY topic_id"
        ).fetchall()

        # Dashboard statistics
        total_resources = connection.execute(
            "SELECT COUNT(*) FROM information_items"
        ).fetchone()[0]

        total_topics = connection.execute(
            "SELECT COUNT(*) FROM topics"
        ).fetchone()[0]

        total_sources = connection.execute(
            "SELECT COUNT(*) FROM sources"
        ).fetchone()[0]

        # Search and filtering
        query = """
            SELECT i.title, i.summary, i.url, i.publication_date,
                   t.topic_name, s.source_name
            FROM information_items i
            JOIN topics t ON i.topic_id = t.topic_id
            JOIN sources s ON i.source_id = s.source_id
            WHERE 1=1
        """

        parameters = []

        if selected_topic != "all":
            query += " AND t.topic_id = ?"
            parameters.append(selected_topic)

        if search_query:
            query += """
                AND (
                    i.title LIKE ?
                    OR i.summary LIKE ?
                    OR t.topic_name LIKE ?
                    OR s.source_name LIKE ?
                )
            """

            search_term = "%" + search_query + "%"
            parameters.extend([search_term] * 4)

        query += " ORDER BY i.item_id"

        items = connection.execute(
            query, parameters
        ).fetchall()

    return render_template(
        "index.html",
        topics=topics,
        items=items,
        selected_topic=selected_topic,
        search_query=search_query,
        total_resources=total_resources,
        total_topics=total_topics,
        total_sources=total_sources
    )


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
