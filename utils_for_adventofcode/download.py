import os
import requests
from pathlib import Path

def download_input(year: int, day: int, cookie_name: str = "session_cookie.txt"):
    # Project root = parent folder of utils_for_adventofcode
    project_root = Path(__file__).resolve().parents[1]

    # Force cookie to be searched in root ONLY
    cookie_file = project_root / Path(cookie_name).name

    day_folder = project_root / f"day_{day:02d}"
    input_file = day_folder / f"input_day{day}.txt"
    print(f"Looking for cookie file at: {cookie_file}")

    if not cookie_file.exists():
        print("❌ session_cookie.txt not found in project root.")
        return

    session_cookie = cookie_file.read_text().strip()
    print(f"Cookie loaded (length={len(session_cookie)})")

    # Create day folder if missing
    day_folder.mkdir(parents=True, exist_ok=True)

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    print(f"\nDownloading input from {url} ...")
    response = requests.get(url, cookies={'session': session_cookie})

    if response.status_code == 200:
        input_file.write_text(response.text)
        print(f"🎉 Input saved to {input_file}")
    else:
        print(f"❌ HTTP {response.status_code} — cookie may be expired/invalid")
