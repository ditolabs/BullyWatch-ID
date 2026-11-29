import os
import re
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from datetime import datetime

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
MODEL_NAME = "gemini-3.5-flash-lite"
DATA_JS_PATH = os.path.join(os.path.dirname(__file__), "data.js")

SEARCH_QUERIES = [
    # Media Pers & Investigasi
    "kasus perundungan siswa sekolah",
    "kasus bullying siswi malang",
    "kasus penganiayaan santri pesantren",
    "kasus kekerasan taruna senior kedinasan",
    "kasus perpeloncoan mahasiswa ospek",
    # Investigasi Media Sosial (Viral X, Twitter, Instagram, TikTok)
    "viral twitter kasus bullying siswa sekolah",
    "viral x kasus perundungan santri pesantren",
    "viral tiktok kekerasan pelajar siswa smp sma",
    "kasus penganiayaan viral instagram sekolah"
]

def fetch_rss_articles():
    seen_links = set()
    articles = []
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

    for query in SEARCH_QUERIES:
        url = f"https://news.google.com/rss/search?q={urllib.parse.quote(query)}&hl=id&gl=ID&ceid=ID:id"
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=12) as resp:
                root = ET.fromstring(resp.read())
                for item in root.findall(".//item")[:10]:
                    title = item.find("title").text if item.find("title") is not None else ""
                    link = item.find("link").text if item.find("link") is not None else ""
                    pubDate = item.find("pubDate").text if item.find("pubDate") is not None else ""
                    source = item.find("source").text if item.find("source") is not None else "Media Pers"
                    if link and link not in seen_links and len(title) > 15:
                        seen_links.add(link)
                        articles.append({
                            "title": title,
                            "link": link,
                            "date": pubDate,
                            "source": source
                        })
        except Exception as e:
            print(f"[-] Error fetching RSS for '{query}': {e}")
    return articles

def extract_case_with_gemini(article):
    if not GEMINI_API_KEY:
        return None

    prompt = f"""Kamu adalah data engineer etika publik di Indonesia.
Analisis judul berita perundungan berikut dan tentukan apakah ini insiden perundungan/bullying/kekerasan pendidikan yang spesifik di Indonesia:
Judul: {article['title']}
Sumber: {article['source']}

ATURAN HUKUM KETAT (UU No. 35/2014 & UU SPPA):
- Nama anak/korban/pelaku di bawah umur WAJIB DISAMARKAN menjadi inisial (misal: "Siswi SN (17)", "Siswa A (14)").
- JANGAN PERNAH menampilkan nama lengkap anak di bawah umur.

Tentukan juga jenis sumber berita ('Media Pers' jika dari portal berita berita nasional/lokal, atau 'Viral X (Twitter)' / 'Viral Instagram / TikTok' jika berawal dari laporan warga di media sosial).

Format output WAJIB HANYA JSON tanpa blok markdown:
{{
  "is_case": true/false,
  "tanggal": "YYYY-MM-DD",
  "lokasi": "Nama sekolah / kampus / pesantren spesifik",
  "kabupaten": "Nama Kabupaten/Kota di Indonesia",
  "provinsi": "Nama Provinsi di Indonesia",
  "jenjang": "SD / SMP / SMA / SMK / Perguruan Tinggi / Kedinasan / Keagamaan / Asrama",
  "kategori": "Fisik / Verbal & Relasional / Cyberbullying / Hazing & Pemerasan / Geng / Fisik",
  "korban": 1,
  "status_hukum": "Contoh: 4 Pelaku Ditetapkan Tersangka ABH / Proses Penyelidikan",
  "kronologi": "Ringkasan objektif 1-2 kalimat dengan inisial anonim.",
  "sumber": "{article['source']}",
  "url_berita": "{article['link']}"
}}
Jika berita hanya opini, seminar, kasus luar negeri, atau bukan perundungan spesifik, set is_case: false.
"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
    payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode('utf-8')
    req = urllib.request.Request(url, data=payload, headers={'Content-Type': 'application/json'})
    
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode())
            text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            if text.startswith("```"):
                text = re.sub(r"^```json\s*|^```\s*|```$", "", text, flags=re.MULTILINE).strip()
            parsed = json.loads(text)
            if parsed.get("is_case") and parsed.get("kabupaten") and parsed.get("lokasi"):
                return parsed
    except Exception as e:
        print(f"[-] Gemini parse failed for '{article['title'][:30]}...':", e)
    return None

def run_scraper():
    print(f"[*] Menjalankan scraper BullyWatch ID pada {datetime.now()}...")
    if not os.path.exists(DATA_JS_PATH):
        print("[-] File data.js tidak ditemukan!")
        return

    with open(DATA_JS_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    # Ekstrak data JSON yang ada
    m_data = re.search(r'cases\s*:\s*(\[[\s\S]*?\])\s*\}\s*;', content)
    m_coords = re.search(r'geoCoords\s*:\s*(\{[\s\S]*?\})\s*,\s*\n\s*cases', content)

    if not m_data or not m_coords:
        print("[-] Gagal mengekstrak struktur window.BULLY_DATA")
        return

    cases = json.loads(m_data.group(1))
    coords = json.loads(m_coords.group(1))
    existing_locations = {c.get("lokasi", "").lower() for c in cases}

    print(f"[+] Total kasus saat ini: {len(cases)}")
    articles = fetch_rss_articles()
    print(f"[+] Artikel berita terkumpul: {len(articles)}")

    added = 0
    for art in articles:
        case_data = extract_case_with_gemini(art)
        if case_data:
            loc = case_data.get("lokasi", "").strip()
            if loc.lower() not in existing_locations and len(loc) > 3:
                existing_locations.add(loc.lower())
                case_data.pop("is_case", None)
                case_data["id"] = len(cases) + 1
                cases.insert(0, case_data) # Tambah di paling atas (terbaru)
                added += 1
                print(f"[+] KASUS BARU DITEMUKAN: [{case_data.get('kabupaten')}] {loc}")

    if added > 0:
        # Re-number ID secara konsisten
        for idx, c in enumerate(cases, 1):
            c["id"] = idx

        new_data_js = f"""// ============================================================
//  BullyWatch ID — Database Kasus Perundungan & Kekerasan Terbuka
//  Diperbarui otomatis oleh Scraper + Gemini AI
//  Format: window.BULLY_DATA diakses oleh index.html
//  Standar Etika: Anonimisasi Anak (UU No. 35/2014 & UU SPPA No. 11/2012)
// ============================================================

window.BULLY_DATA = {{

  lastUpdated: "{datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')}",

  geoCoords: {json.dumps(coords, indent=4, ensure_ascii=False)},

  cases: {json.dumps(cases, indent=4, ensure_ascii=False)}
}};
"""
        with open(DATA_JS_PATH, "w", encoding="utf-8") as f:
            f.write(new_data_js)
        print(f"[SUCCESS] Berhasil menambahkan {added} kasus baru! Total sekarang: {len(cases)} kasus.")
    else:
        print("[*] Tidak ada kasus baru yang lolos verifikasi duplikasi.")

if __name__ == "__main__":
    run_scraper()
