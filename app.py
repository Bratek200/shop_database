from flask import Flask, render_template
import psycopg2
import pandas as pd

app = Flask(__name__)

def get_customers():
    # Połączenie z lokalną bazą PostgreSQL
    conn = psycopg2.connect(
        host="localhost",
        database="shop",       # nazwa twojej bazy
        user="postgres",       # twój użytkownik
        password="admin123",   # twoje hasło
        port=5432
    )

    df = pd.read_sql("SELECT * FROM customers;", conn)
    conn.close()
    return df

@app.route("/")
def index():
    df = get_customers()
    data = df.to_dict(orient="records")
    columns = df.columns.tolist()
    return render_template("index.html", data=data, columns=columns)

if __name__ == "__main__":
    app.run(debug=True)
