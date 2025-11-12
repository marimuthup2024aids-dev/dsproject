from flask import Flask, render_template, request
import pandas as pd
import plotly.express as px
import plotly.io as pio
import os

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'csv'

@app.route('/', methods=['GET', 'POST'])
def index():
    stats = None
    plots = {}
    if request.method == 'POST':
        file = request.files['file']
        if file and allowed_file(file.filename):
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(filepath)
            df = pd.read_csv(filepath)
            # Data cleaning
            df = df.dropna(subset=["Age", "Gender", "Speed_of_Impact", "Helmet_Used", "Seatbelt_Used", "Survived"])
            df["Speed_of_Impact"] = pd.to_numeric(df["Speed_of_Impact"], errors="coerce")
            df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
            df = df.dropna(subset=["Speed_of_Impact", "Age"])
            stats = df.describe().to_html(classes='table table-striped')
            # Age histogram
            fig_age = px.histogram(df, x="Age", color="Survived", barmode="group", nbins=20, title="Survival by Age")
            plots['age'] = pio.to_html(fig_age, full_html=False)
            # Gender count
            fig_gender = px.histogram(df, x="Gender", color="Survived", barmode="group", title="Survival by Gender")
            plots['gender'] = pio.to_html(fig_gender, full_html=False)
            # Helmet use
            fig_helmet = px.histogram(df, x="Helmet_Used", color="Survived", barmode="group", title="Survival by Helmet Use")
            plots['helmet'] = pio.to_html(fig_helmet, full_html=False)
            # Seatbelt use
            fig_seatbelt = px.histogram(df, x="Seatbelt_Used", color="Survived", barmode="group", title="Survival by Seatbelt Use")
            plots['seatbelt'] = pio.to_html(fig_seatbelt, full_html=False)
            # Speed of impact
            fig_speed = px.histogram(df, x="Speed_of_Impact", color="Survived", barmode="group", nbins=20, title="Survival by Speed of Impact")
            plots['speed'] = pio.to_html(fig_speed, full_html=False)
    return render_template('index.html', stats=stats, plots=plots)

if __name__ == '__main__':
    app.run(debug=True)
