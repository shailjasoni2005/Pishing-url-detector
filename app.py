from flask import Flask, render_template, request
from urllib.parse import urlparse
from blacklist_check import check_blacklist
from heuristic_check import is_suspicious_url
from domain_age_check import domain_age
from redirection_check import check_redirection

app = Flask(__name__)

def is_phishing(url):
    domain = urlparse(url).netloc
    return (
        check_blacklist(url) or
        is_suspicious_url(url) or
        domain_age(domain) or
        check_redirection(url)
    )

@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        url = request.form["url"]
        result = "⚠️ Phishing URL Detected!" if is_phishing(url) else "✅ URL Seems Safe"
    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)