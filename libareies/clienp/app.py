from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("book_fair.db")
    conn.row_factory = sqlite3.Row
    return conn


@app.route("/", methods=["GET", "POST"])
def search():

    conn = get_db()
    cur = conn.cursor()

    books = []
    searched = False
    not_found = False

    # -------------------------
    # Book Request Submission
    # -------------------------
    if request.method == "POST":
        book_name = request.form.get("request_book")

        if book_name:
            cur.execute(
                "INSERT INTO requested_books (book_name) VALUES (?)",
                (book_name,)
            )
            conn.commit()

        conn.close()
        return redirect(url_for("search"))

    # -------------------------
    # Search Logic
    # -------------------------
    book_name = request.args.get("book_name")
    author = request.args.get("author")
    year = request.args.get("year")

    if book_name or author or year:
        searched = True
        query = "SELECT * FROM books WHERE 1=1"
        params = []

        if book_name:
            query += " AND book_name LIKE ?"
            params.append(f"%{book_name}%")

        if author:
            query += " AND author LIKE ?"
            params.append(f"%{author}%")

        if year:
            query += " AND year = ?"
            params.append(year)

        cur.execute(query, params)
        books = cur.fetchall()

    elif request.args.get("search_book"):
        searched = True
        value = request.args.get("search_book")
        cur.execute(
            "SELECT * FROM books WHERE book_name LIKE ?",
            (f"%{value}%",)
        )
        books = cur.fetchall()

    elif request.args.get("search_author"):
        searched = True
        value = request.args.get("search_author")
        cur.execute(
            "SELECT * FROM books WHERE author LIKE ?",
            (f"%{value}%",)
        )
        books = cur.fetchall()

    elif request.args.get("search_stall"):
        searched = True
        value = request.args.get("search_stall")
        cur.execute(
            "SELECT * FROM books WHERE stall_no = ?",
            (value,)
        )
        books = cur.fetchall()

    if searched and not books:
        not_found = True

    # -------------------------
    # Fetch Requested Books
    # -------------------------
    cur.execute("SELECT book_name FROM requested_books")
    requests = cur.fetchall()

    conn.close()

    return render_template(
        "search.html",
        books=books,
        searched=searched,
        not_found=not_found,
        requests=requests
    )


if __name__ == "__main__":
    app.run(debug=True,host="0.0.0.0", port=12345)