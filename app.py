from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! My Flask application is updated through CD."
@app.route("/health")
def health():
    return {"status": "healthy"}

