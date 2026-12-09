"""Generate QR images for places in data/places.json.

Set BASE_URL to the public root URL where index.html is hosted.
Example: https://example.com/guide/
"""
import json
import os
from pathlib import Path
from urllib.parse import urlencode, urljoin

BASE_URL = os.environ.get("BASE_URL", "https://example.com/")
ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "data" / "places.json"
OUTPUT_DIR = ROOT / "qr_codes"


def main():
    if "example.com" in BASE_URL:
        print("تنبيه: عدّل BASE_URL في generate_qr.py أو عرّف متغير البيئة BASE_URL قبل إنشاء رموز QR.")

    if not DATA_FILE.exists():
        raise SystemExit(f"ملف البيانات غير موجود: {DATA_FILE}")

    with DATA_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    places = data.get("places", [])
    if not places:
        print("لا توجد معالم في data/places.json؛ لم يتم إنشاء رموز QR.")
        return

    try:
        import qrcode
    except ImportError:
        raise SystemExit("ثبّت المكتبة أولاً بالأمر: py -m pip install -r requirements.txt")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    base = BASE_URL.rstrip("/") + "/"

    for place in places:
        place_id = str(place["id"])
        target_url = urljoin(base, "index.html") + "?" + urlencode({"place": place_id})
        image = qrcode.make(target_url)
        output_path = OUTPUT_DIR / f"{place_id}.png"
        image.save(output_path)
        print(f"تم إنشاء: {output_path.name} -> {target_url}")


if __name__ == "__main__":
    main()
