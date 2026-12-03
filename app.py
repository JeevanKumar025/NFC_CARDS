from flask import Flask, redirect, request
import sqlite3

app = Flask(__name__)

CARDS = ["001", "002", "003", "004", "005"]

def setup():
    con = sqlite3.connect("cards.db")
    con.execute("""
        CREATE TABLE IF NOT EXISTS cards (
            id TEXT PRIMARY KEY,
            url TEXT
        )
    """)
    for card in CARDS:
        con.execute(
            "INSERT OR IGNORE INTO cards VALUES (?, ?)",
            (card, "")
        )
    con.commit()
    con.close()

@app.route("/")
def home():
    return "NFC Cards system is running!"

@app.route("/c/<card_id>")
def card(card_id):
    con = sqlite3.connect("cards.db")
    result = con.execute(
        "SELECT url FROM cards WHERE id=?", (card_id,)
    ).fetchone()
    con.close()

    if not result or not result[0]:
        return "This card is not activated yet."

    return redirect(result[0])

if __name__ == "__main__":
    setup()
    app.run(debug=True)
