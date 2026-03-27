import csv
import os
from pathlib import Path

from flask import Flask, render_template,url_for, request,redirect
app = Flask(__name__)
DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
DATA_DIR.mkdir(exist_ok=True)

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/destinations')
def destinations():
    return render_template("destinations.html")

@app.route('/about')
def about():
    return render_template("about.html")

@app.route('/contact')
def contact():
    message = request.args.get("message")
    return render_template("contact.html", message=message)

@app.route('/greet/<name>')
def greet(name):
    return f"Hey... , {name}!"


@app.route('/category/<category>/<name>')
def category(category, name):
    return f"Category: {category}, Name: {name}"

@app.route('/details/<category>/<int:prodid>')
def details(category, prodid):
    return f"Category: {category}, Product ID: {prodid}"

@app.route('/submit', methods=['POST'])
def submit():
    form_data = request.form.to_dict()
    print(form_data)
    csv_file = DATA_DIR / "contact_submissions.csv"
    file_exists = csv_file.exists()

    with csv_file.open('a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(['name', 'email', 'message'])
        writer.writerow([
            form_data.get("name", "").strip(),
            form_data.get("email", "").strip(),
            form_data.get("message", "").strip()
        ])

    name = form_data.get("name", "").strip() or "Traveler"
    return redirect(url_for('contact', message=f"Thank you, {name}. Your message has been submitted successfully."))

if __name__ == '__main__':
    app.run(debug=True)
