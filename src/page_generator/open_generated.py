import tempfile
import time
import webbrowser
from pathlib import Path

import requests

use_html_server = False
reopen = True
show_unmarked = True
open_new_tabs = True
ip = "127.0.0.1"
port = 8000

BASE_DIR = Path(tempfile.gettempdir()) / "live_gtfo_svgs"
BASE_DIR.mkdir(exist_ok=True)
id_set = set()

def open_generated_svg(svg: str, unmarked, id):
    if use_html_server:
        if open_new_tabs == True and id not in id_set:
            id_set.add(id)
            webbrowser.open(f"http://{ip}:{port}/?id={id}")
        if not show_unmarked:
            unmarked = []
        requests.post(f"http://{ip}:{port}/svg/{id}", json={"svg": svg, "unmarked": unmarked})
        return
        
    svg_path = BASE_DIR / f"live_{id}.svg"
    svg_path.write_text(svg, encoding="utf-8")

    url = f"file://{svg_path}?t={time.time()}"
    if reopen or id not in id_set:
        id_set.add(id)
        webbrowser.open(url)

def report_error(message: str):
    if use_html_server:
        for id in id_set:
            requests.post(f"http://{ip}:{port}/svg/{id}", json={"error": message})