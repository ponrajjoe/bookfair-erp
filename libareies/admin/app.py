from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey123"

# -------------------------
# Admin Credentials
# -------------------------
ADMIN_USERNAME = "ADMIN"
ADMIN_PASSWORD = "2026"

# -------------------------
# Database Connection
# -------------------------
def get_db():
    conn = sqlite3.connect("book_fair.db")
    conn.row_factory = sqlite3.Row
    return conn

# -------------------------
# Login Page
# -------------------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
            session["admin"] = True
            return redirect(url_for("index"))
        else:
            return render_template("login.html", error="Invalid Credentials")

    return render_template("login.html")

# -------------------------
# Logout
# -------------------------
@app.route("/logout")
def logout():
    session.pop("admin", None)
    return redirect(url_for("login"))

# -------------------------
# Home Page (Protected)
# -------------------------
@app.route("/", methods=["GET", "POST"])
def index():

    if not session.get("admin"):
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()

    # Add new book
    if request.method == "POST":
        book_name = request.form["book_name"]
        author = request.form["author"]
        year = request.form["year"]
        stall_no = request.form["stall_no"]

        cur.execute("""
            INSERT INTO books (book_name, author, year, stall_no)
            VALUES (?, ?, ?, ?)
        """, (book_name, author, year, stall_no))

        conn.commit()
        return redirect(url_for("index"))

    # Fetch all books
    cur.execute("SELECT * FROM books")
    books = cur.fetchall()

    # Fetch requested books grouped by name
    cur.execute("""
        SELECT book_name, COUNT(*) as total_requests
        FROM requested_books
        GROUP BY book_name
        ORDER BY total_requests DESC
    """)
    requested_books = cur.fetchall()

    conn.close()

    return render_template("index.html",
                           books=books,
                           requested_books=requested_books)

# -------------------------
# Delete Book
# -------------------------
@app.route("/delete/<int:id>")
def delete(id):

    if not session.get("admin"):
        return redirect(url_for("login"))

    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM books WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return redirect(url_for("index"))

# -------------------------
# Run
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)