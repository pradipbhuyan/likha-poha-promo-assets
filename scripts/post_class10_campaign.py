"""Publish the three-day Class 10 books campaign without changing the normal queue."""
import json
import os
import time
import urllib.parse
import urllib.request

API = "https://graph.facebook.com/v20.0"
IMAGE_URL = "https://pradipbhuyan.github.io/likha-poha-promo-assets/class10-pdf-books-coming-soon-20261217.jpg"
CAPTION = (
    "Class 10 Maths + Science PDF books are coming soon! 📚\n\n"
    "Visual notes, worked examples, and practice with answers.\n"
    "Learn • Practice • Excel\n\n"
    "Visit store.likhapoha.in for updates.\n\n"
    "#LikhaPohaAI #Class10 #Maths #Science #CBSE #StudyResources"
)
TOKEN = os.environ["META_ACCESS_TOKEN"].strip()
ACCOUNT = os.environ["IG_BUSINESS_ACCOUNT_ID"].strip()


def request(path, params, method="POST"):
    encoded = urllib.parse.urlencode(params).encode("utf-8")
    url = f"{API}/{path}"
    if method == "GET":
        url += "?" + encoded.decode("ascii")
        encoded = None
    req = urllib.request.Request(url, data=encoded, method=method)
    with urllib.request.urlopen(req, timeout=60) as response:
        return json.load(response)


def main():
    container = request(
        f"{ACCOUNT}/media",
        {"image_url": IMAGE_URL, "caption": CAPTION, "access_token": TOKEN},
    )
    container_id = container["id"]
    for _ in range(30):
        status = request(
            container_id, {"fields": "status_code", "access_token": TOKEN}, "GET"
        ).get("status_code")
        if status == "FINISHED":
            break
        if status in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"Instagram media container status: {status}")
        time.sleep(10)
    else:
        raise RuntimeError("Instagram media container did not become ready")
    published = request(
        f"{ACCOUNT}/media_publish",
        {"creation_id": container_id, "access_token": TOKEN},
    )
    print("Published Instagram media:", published["id"])


if __name__ == "__main__":
    main()
