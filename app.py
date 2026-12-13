from flask import Flask, jsonify, render_template   #imports the Flask library + jsonify + render_templates locally in the file

app = Flask(__name__)   #creates the app itself and tells Flask where the file is located

@app.route("/api/greet")   #decorator that connects the address to the function under it
def get_greet():   #defines a function get_greet that runs whenever the route (@app.route) is in use
    return jsonify({"greet": "Hei fra backend!"})   #creates a Python dict, wraps it in JSON to send to frontend

@app.route("/")   #decorator that connects the address to the function under it
def home():   #defines a function home that serves the page when the "/" address is visited
    return render_template("index.html")   #serves the HTML page from the templates folder

if __name__ == "__main__":  #code defined inside the if-statement only runs when the app is run directly
    app.run(debug=True)   #starts local webserver and runs app