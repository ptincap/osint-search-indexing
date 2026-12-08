# -*- coding: utf-8 -*-
"""cek situs apakah terindeks google — Streamlit app

Cek apakah daftar domain terindeks Google dengan memeriksa robots.txt
dan meta noindex pada halaman utama masing-masing domain.
"""

import csv
import io
import re
from urllib.parse import urljoin

import requests
import streamlit as st
from bs4 import BeautifulSoup
from bs4.element import Tag

OUTPUT_FILE = "hasil_cek_situs.csv"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/124.0.0.0 Safari/537.36"
    )
}


def normalize_url(raw_entry: str) -> str:
    entry = raw_entry.strip()
    if not entry:
        return ""
    if not entry.startswith(("http://", "https://")):
        return f"https://{entry}"
    return entry


def check_robots_txt(base_url: str) -> tuple[str, str]:
    robots_url = urljoin(base_url, "/robots.txt")
    try:
        resp = requests.get(robots_url, headers=HEADERS, timeout=10, allow_redirects=True)
        status = str(resp.status_code)
        if resp.status_code == 200 and resp.text:
            text = resp.text
            blocks_all = False
            has_disallow = False

            for block in re.split(r"\n\s*\n", text):
                current_agents: list[str] = []

                for raw_line in block.splitlines():
                    line = raw_line.split("#", 1)[0].strip()
                    if not line or ":" not in line:
                        continue

                    field, value = line.split(":", 1)
                    field = field.strip().lower()
                    value = value.strip()

                    if field == "user-agent":
                        current_agents.append(value.lower())
                    elif field == "disallow" and value:
                        has_disallow = True
                        if "*" in current_agents and value == "/":
                            blocks_all = True

            if blocks_all:
                ringkasan = "200 OK (Disallow: / untuk *)"
            elif has_disallow:
                ringkasan = "200 OK (Ada aturan Disallow)"
            else:
                ringkasan = "200 OK (Tidak ada Disallow)"
            return status, ringkasan
        return status, f"HTTP {resp.status_code}"
    except requests.RequestException as exc:
        return "ERR", f"Gagal ambil robots.txt ({type(exc).__name__})"


def check_noindex(resp: requests.Response) -> tuple[str, str]:
    sources: list[str] = []

    # 1. Cek HTTP Header X-Robots-Tag
    x_robots = resp.headers.get("X-Robots-Tag", "")
    if "noindex" in x_robots.lower():
        sources.append(f"Header X-Robots-Tag: {x_robots.strip()}")

    # 2. Cek Meta Tag <meta name="robots" ...> atau <meta name="googlebot" ...>
    content_type = resp.headers.get("Content-Type", "").lower()
    if "html" in content_type or resp.text.lstrip().startswith("<"):
        soup = BeautifulSoup(resp.text, "html.parser")
        for meta in soup.find_all("meta"):
            name = get_meta_attribute(meta, "name").strip().lower()
            content = get_meta_attribute(meta, "content").strip().lower()
            if name in ("robots", "googlebot") and "noindex" in content:
                sources.append(f"Meta {name}: {content}")

    if sources:
        return "YA", " | ".join(sources)
    return "TIDAK", ""


def get_meta_attribute(meta: Tag, attribute: str) -> str:
    value = meta.attrs.get(attribute)
    if isinstance(value, list):
        return " ".join(str(item) for item in value)
    if isinstance(value, str):
        return value
    return ""


def check_domain(raw_domain: str) -> dict[str, str]:
    url = normalize_url(raw_domain)
    row = {
        "input_domain": raw_domain.strip(),
        "url_diperiksa": url,
        "final_url": "",
        "http_status": "",
        "robots_status": "",
        "robots_ringkasan": "",
        "meta_noindex": "",
        "detail_noindex": "",
        "catatan": "",
    }

    try:
        resp = requests.get(url, headers=HEADERS, timeout=15, allow_redirects=True)
        row["final_url"] = resp.url
        row["http_status"] = str(resp.status_code)

        robots_status, robots_ringkasan = check_robots_txt(resp.url)
        row["robots_status"] = robots_status
        row["robots_ringkasan"] = robots_ringkasan

        noindex_flag, noindex_detail = check_noindex(resp)
        row["meta_noindex"] = noindex_flag
        row["detail_noindex"] = noindex_detail
    except requests.RequestException as exc:
        row["http_status"] = "ERR"
        row["robots_status"] = "ERR"
        row["robots_ringkasan"] = "-"
        row["meta_noindex"] = "-"
        row["catatan"] = f"{type(exc).__name__}: {exc}"

    return row


def build_csv(results: list[dict[str, str]]) -> bytes:
    fieldnames = [
        "input_domain",
        "url_diperiksa",
        "final_url",
        "http_status",
        "robots_status",
        "robots_ringkasan",
        "meta_noindex",
        "detail_noindex",
        "catatan",
    ]
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)
    return buf.getvalue().encode("utf-8-sig")


def main() -> None:
    st.set_page_config(page_title="Cek Situs Terindeks Google", layout="wide")
    st.title("🔍 Cek Situs Apakah Terindeks Google")
    st.write(
        "Unggah file teks (.txt) berisi daftar domain (satu domain per baris). "
        "Aplikasi akan memeriksa robots.txt dan meta tag noindex pada setiap domain."
    )

    with st.expander("📄 Contoh format file input domain"):
        st.code(
            """# Ini adalah baris komentar, akan dilewati
# Tulis satu domain atau URL per baris

google.com
https://example.com
http://subdomain.test.org

wikipedia.org
""",
            language="text",
        )

    uploaded = st.file_uploader("Unggah file daftar domain (.txt)", type=["txt"])

    if uploaded is not None:
        file_content = uploaded.read().decode("utf-8-sig")

        domains = [
            line.strip()
            for line in file_content.splitlines()
            if line.strip() and not line.strip().startswith("#")
        ]

        if not domains:
            st.warning("Tidak ada domain yang ditemukan di dalam file.")
            return

        st.info(f"Ditemukan {len(domains)} domain untuk diperiksa.")
        st.caption(
            "Domain diperiksa satu per satu. Untuk daftar besar, proses bisa memakan "
            "waktu; hasil akan mulai muncul bertahap."
        )

        if st.button("🚀 Mulai Memeriksa", type="primary"):
            st.subheader("📊 Hasil Pemeriksaan")
            st.caption("Hasil akan muncul bertahap selama pemeriksaan berjalan.")
            progress = st.progress(0)
            status_text = st.empty()
            results_table = st.empty()
            results: list[dict[str, str]] = []

            for i, d in enumerate(domains, 1):
                status_text.text(f"[{i}/{len(domains)}] Memeriksa: {d}")
                try:
                    res = check_domain(d)
                    results.append(res)
                except Exception as e:
                    results.append({
                        "input_domain": d.strip(),
                        "url_diperiksa": normalize_url(d),
                        "final_url": "",
                        "http_status": "FATAL_ERR",
                        "robots_status": "ERR",
                        "robots_ringkasan": "-",
                        "meta_noindex": "-",
                        "detail_noindex": "",
                        "catatan": f"Fatal Error: {type(e).__name__}: {e}",
                    })
                progress.progress(i / len(domains))

                if i == 1 or i % 10 == 0 or i == len(domains):
                    results_table.dataframe(
                        results,
                        width="stretch",
                        hide_index=True,
                    )

            status_text.text("Selesai memeriksa semua domain.")

            st.success(f"Selesai memproses {len(results)} domain.")

            csv_bytes = build_csv(results)
            st.caption("File CSV sudah siap. Klik tombol berikut untuk mengunduhnya.")
            st.download_button(
                label="⬇️ Unduh Hasil (CSV)",
                data=csv_bytes,
                file_name=OUTPUT_FILE,
                mime="text/csv",
                on_click="ignore",
            )


if __name__ == "__main__":
    main()
