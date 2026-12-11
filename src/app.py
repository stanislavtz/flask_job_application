from flask import Flask, render_template, request, redirect, url_for, flash
from database import SessionLocal
from models import Candidate
import os
import time

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY")

@app.route('/job', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        f_name = request.form.get('first_name')
        l_name = request.form.get('last_name')
        email = request.form.get('email')
        date = request.form.get("date")
        occupation = request.form.get("occupation")

        candidate = Candidate(
            first_name=f_name,
            last_name=l_name,
            email=email,
            date=date,
            occupation=occupation
        )

        with SessionLocal() as session:
            session.add(candidate)
            session.commit()

        flash(f"{f_name} have successfully submitted for a job!", "success")

        return render_template('index.html', redirect_url=url_for('home'))

    return render_template('index.html')


@app.route('/')
def home():
    return render_template('home.html')



if __name__ == '__main__':
    app.run(debug=True)
