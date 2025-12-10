from flask import Flask, render_template, request
import requests
from urllib.parse import quote_plus

app = Flask(__name__)


@app.route("/")
def index():
    """
    Render the homepage template.
    """
    return render_template("index.html")


@app.route("/qr-generator", methods=["GET", "POST"])
def qr_generator():
    """
    Display a form to generate a QR code and show the QR code image once
    the user submits a URL or text. Uses Google's chart API to generate
    the QR code image on the client side without requiring additional
    Python dependencies.
    """
    qr_url = None
    if request.method == "POST":
        data = request.form.get("data", "").strip()
        if data:
            # Encode the user input for inclusion in the QR code URL.
            encoded = quote_plus(data)
            qr_url = f"https://chart.googleapis.com/chart?cht=qr&chs=300x300&chl={encoded}"
    return render_template("qr_generator.html", qr_url=qr_url)


@app.route("/ip-lookup", methods=["GET", "POST"])
def ip_lookup():
    """
    Display a form to lookup IP reputation and return information about
    whether the IP is associated with malicious activity. Uses the
    ipapi.is API which provides flags such as abuser, tor, proxy, and vpn.
    """
    result = None
    error = None
    if request.method == "POST":
        ip = request.form.get("ip", "").strip()
        if ip:
            try:
                response = requests.get("https://api.ipapi.is", params={"q": ip}, timeout=10)
                if response.status_code == 200:
                    data = response.json()
                    # Basic check: ensure the response includes expected fields
                    if data and isinstance(data, dict):
                        result = {
                            "ip": data.get("ip", ip),
                            "is_abuser": data.get("is_abuser"),
                            "abuser_score": None,
                            "is_tor": data.get("is_tor"),
                            "is_proxy": data.get("is_proxy"),
                            "is_vpn": data.get("is_vpn"),
                            "company": None,
                        }
                        # Extract abuser score if available
                        company = data.get("company")
                        if company and isinstance(company, dict):
                            result["abuser_score"] = company.get("abuser_score")
                            result["company"] = company.get("name")
                    else:
                        error = "Unexpected response format from IP API."
                else:
                    error = f"IP API returned status code {response.status_code}."
            except Exception as exc:
                error = f"Error looking up IP: {exc}"
    return render_template("ip_lookup.html", result=result, error=error)


@app.route("/email-lookup", methods=["GET", "POST"])
def email_lookup():
    """
    Display a form to check whether an email address has been involved in a
    data breach using the LeakCheck public API. The API returns the
    number of breaches and details about the sources. If no breaches are
    found or the API returns an error, an appropriate message is shown.
    """
    result = None
    error = None
    if request.method == "POST":
        email = request.form.get("email", "").strip()
        if email:
            try:
                response = requests.get(
                    "https://leakcheck.io/api/public",
                    params={"check": email},
                    timeout=10,
                )
                if response.status_code == 200:
                    data = response.json()
                    # Expect keys: success, found, fields, sources
                    if data.get("success"):
                        result = {
                            "email": email,
                            "found": data.get("found", 0),
                            "fields": data.get("fields", []),
                            "sources": data.get("sources", []),
                        }
                    else:
                        # API indicates failure
                        error = "The email could not be checked. Please try again later."
                else:
                    error = f"LeakCheck API returned status code {response.status_code}."
            except Exception as exc:
                error = f"Error checking email: {exc}"
    return render_template("email_lookup.html", result=result, error=error)


@app.route("/about")
def about():
    """
    Render the About page with information about the author and
    application.
    """
    return render_template("about.html")


if __name__ == "__main__":
    # Run the Flask development server with debug mode enabled.
    app.run(debug=True)