import pandas as pd
from flask import Flask, jsonify, render_template   #imports the Flask library + jsonify + render_templates locally in the file

app = Flask(__name__)   #creates the app itself and tells Flask where the file is located

@app.route("/")   #decorator that connects the address to the function under it
def home():   #defines a function home that serves the page when the "/" address is visited
    return render_template("index.html")   #serves the HTML page from the templates folder

@app.route("/api/greet")   #decorator that connects the address to the function under it
def get_greet():   #defines a function get_greet that runs whenever the route (@app.route) is in use
    return jsonify({"greet": "Hei fra backend!"})   #creates a Python dict, wraps it in JSON to send to frontend

@app.route("/api/data")   #decorator that connects the address to the function under it
def get_data():   #defines a function get_data that runs whenever the route (@app.route) is in use
    df = pd.read_csv("data.csv")   #reads the cvs-file using pandas
    data = df.to_dict(orient="records")   #turns the cvs-file into a list of dicts so that JSON can read it, and saves this in the variable "data"
    return jsonify(data)   #returns the variable "data" in JSON format

if __name__ == "__main__":  #code defined inside the if-statement only runs when the app is run directly
    app.run(debug=True)   #starts local webserver and runs app