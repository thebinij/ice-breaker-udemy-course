from urllib.parse import quote_plus
from dotenv import load_dotenv
from flask import Flask, Response, render_template, request, jsonify
import requests
from ice_breaker import ice_break_with
load_dotenv()

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    name = request.form["name"]
    summary, profile_pic_url = ice_break_with(name=name)

    proxied_url = f"/proxy?url={quote_plus(profile_pic_url)}"

    return jsonify(
        {
            "summary_and_facts": summary.to_dict(),
            "picture_url": proxied_url
        }
    )

@app.route("/proxy")
def proxy_image():
    image_url = request.args.get("url")
    if not image_url:
        return "Missing URL", 400

    try:
        response = requests.get(image_url, stream=True)
        response.raise_for_status()

        return Response(
            response.iter_content(chunk_size=1024),
            content_type=response.headers["Content-Type"]
        )
    except requests.exceptions.RequestException:
        return "Image fetch failed", 500

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)