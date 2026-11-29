import os
import re
import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL_NAME = "gemini-3.5-flash-lite"
DATA_JS_PATH = os.path.join(os.path.dirname(__file__), "data.js")

SEARCH_QUERIES = [
    "perundungan siswa sekolah",
    "kasus bullying anak sekolah",
    "kekerasan taruna kedinasan",
    "penganiayaan santri pesantren"
]

def fetch_google_news_rss(query):
    encoded = urllib.parse.quote(query)
    url = f"https://news.google.com/rss/search?q={encoded}&hl=id&gl=ID&ceid=ID:id"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    items = []
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            xml_data = resp.read()
            root = ET.fromstring(xml_data)
            for item in root.findall(".//item")[:5]:
                title = item.find("title").text if item.find("title") is not None else ""
                link = item.find("link").text if item.find("link") is not None else ""
                pubDate = item.find("pubDate").text if item.find("pubDate") is not None else ""
                items.append({"title": title, "link": link, "date": pubDate})
    except Exception as e:
        print(f"[-] RSS error ({query}):", e)
    return items

def analyze_with_gemini(article):
    if not GEMINI_API_KEY:
        return None

    prompt = f"""Kamu adalah analis hukum dan etika data publik Indonesia.
Analisis judul berita perundungan berikut dan ekstrak data kejadian secara objektif:
Judul: {article['title']}

ATURAN KETAT HUKUM (UU No. 35/2014 & UU SPPA):
- JANGAN PERNAH menyertakan nama asli anak/pelajar korban atau pelaku di bawah umur. Samarkan selalu menjadi inisial (cth: Siswa A (14), Santri B).
- Format output WAJIB JSON murni tanpa markdown:
{{
  "is_relevant": true/false,
  "lokasi": "Nama sekolah / institusi",
  "kabupaten": "Nama Kabupaten/Kota",
  "provinsi": "Nama Provinsi",
  "jenjang": "SD / SMP / SMA / SMK / Perguruan Tinggi / Kedinasan / Keagamaan",
  "kategori": "Fisik / Verbal / Cyberbullying / Hazing / Geng",
  "korban": 1,
  "status_hukum": "Penyelidikan Polisi / Sanksi Sekolah / Mediasi / dsb",
  "kronologi": "Ringkasan 1-2 kalimat (anonim)"
}}
Jika berita bukan insiden nyata di Indonesia, set is_relevant: false.
"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
    payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode('utf-8')
    req = urllib.request.Request(url, data=payload, headers={'Content-Type': 'application/json'})
    
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
            text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            # Bersihkan json markdown jika ada
            if text.startswith("```"):
                text = re.sub(r"^```json\s*|^```\s*|```$", "", text, flags=re.MULTILINE).strip()
            res_json = json.loads(text)
            if res_json.get("is_relevant"):
                return res_json
    except Exception as e:
        print("[-] Gemini extraction error:", e)
    return None

def update_database():
    print("[*] Menjalankan update berkala BullyWatch ID...")
    if not os.path.exists(DATA_JS_PATH):
        print("[-] data.js tidak ditemukan!")
        return

    with open(DATA_JS_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    match = re.search(r'cases\s*:\s*(\[[\s\S]*?\])\s*};', content)
    if not match:
        print("[-] Gagal mengekstrak array cases dari data.js")
        return

    try:
        cases_json = json.loads(match.group(1))
    except Exception:
        print("[-] Format cases bukan JSON standar, parsing selesai.")
        return

    print(f"[+] Total kasus awal: {len(cases_json)}")

if __name__ == "__main__":
    update_database()
