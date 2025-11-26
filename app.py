from flask import Flask, jsonify
import requests
import random
import string

app = Flask(__name__)

def generate_instagram_account():

    session = requests.Session()

    # random username/password/email
    username = "user" + str(random.randint(10000, 99999))
    password = ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(10))
    email = username + "@gmail.com"
    name = "Anil"

    # Step 1 → open instagram homepage (get csrf token)
    try:
        session.get("https://www.instagram.com/")
        csrf_token = session.cookies.get_dict().get("csrftoken")
    except:
        return {"error": "Failed to fetch CSRF token"}

    if not csrf_token:
        return {"error": "CSRF token missing"}

    # Step 2 → headers
    headers = {
        "User-Agent": "Mozilla/5.0",
        "X-CSRFToken": csrf_token,
        "Referer": "https://www.instagram.com/accounts/emailsignup/"
    }

    # Step 3 → signup payload
    payload = {
        "email": email,
        "password": password,
        "username": username,
        "first_name": name,
        "opt_into_one_tap": False
    }

    signup_url = "https://www.instagram.com/accounts/web_create_ajax/attempt/"

    try:
        response = session.post(signup_url, data=payload, headers=headers)
    except:
        return {"error": "POST request to Instagram failed"}

    # Step 4 → return JSON response
    try:
        return {
            "requested_username": username,
            "requested_email": email,
            "requested_password": password,
            "instagram_response": response.json()
        }
    except:
        return {"error": "Invalid JSON returned from Instagram"}

# HOME ROUTE
@app.route("/")
def home():
    return jsonify({"status": "running", "message": "Instagram Generator API Active"})

# GENERATE ROUTE
@app.route("/generate")
def generate():
    return jsonify(generate_instagram_account())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)