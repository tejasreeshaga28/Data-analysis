from flask import Flask, render_template
import pandas as pd
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

@app.route("/")
def index():

    # Get correct path of csv file
    base_dir = os.path.dirname(os.path.abspath(__file__))
    csv_path = os.path.join(base_dir, "data.csv")

    # Load dataset
    data = pd.read_csv(csv_path)

    # Data Analysis
    average = round(data["Marks"].mean(),2)
    highest = data["Marks"].max()
    lowest = data["Marks"].min()

    # Visualization
    plt.figure(figsize=(6,4))
    plt.bar(data["Name"], data["Marks"])
    plt.title("Student Marks Analysis")
    plt.xlabel("Students")
    plt.ylabel("Marks")

    plt.tight_layout()
    plt.savefig("static/plot.png")
    plt.close()

    return render_template("index.html",
                           avg=average,
                           high=highest,
                           low=lowest)

if __name__ == "__main__":
    app.run(debug=True)