import argparse
import os
import re
import sys
import shutil
from contextlib import closing
from datetime import datetime, timezone, timedelta
from http.client import HTTPException, HTTPSConnection
from pathlib import Path
from tempfile import NamedTemporaryFile


YEAR = 2026
LAST_DAY = 12
BASE_PATH = Path(__file__).resolve().parent
AOC_HOST = "adventofcode.com"
AOC_TIMEZONE = timezone(timedelta(hours=-5))
USER_AGENT = "github.com/jbakes/advent_of_code (contact: https://github.com/jbakes)"


def get_next_day(base_path):
    """Find the next day number based on existing day directories."""
    days = [
        int(folder.name[3:])
        for folder in base_path.iterdir()
        if folder.is_dir() and re.fullmatch(r"day[0-9]+", folder.name)
    ]
    return f"{max(days, default=0) + 1:02d}"


def build_new_day(base_path=BASE_PATH, next_day=None):
    if next_day is None:
        next_day = get_next_day(base_path)
    new_folder = base_path / f"day{next_day}"
    shutil.copytree(base_path / "day00_template", new_folder)

    script = new_folder / f"day{next_day}.py"
    (new_folder / "day00.py").rename(script)
    content = script.read_text(encoding="utf-8")
    content = re.sub(r"^day\s*=\s*['\"]00['\"]", f"day = '{next_day}'", content, flags=re.MULTILINE)
    script.write_text(content, encoding="utf-8")

    print(f"Created {new_folder.name}/{script.name}")


def session_cookie():
    session = os.environ.get("AOC_SESSION", "").strip()
    if not session:
        config = os.environ.get("AOCD_CONFIG_DIR") or os.environ.get("AOCD_DIR")
        config_path = Path(config).expanduser() if config else Path.home() / ".config/aocd"
        try:
            session = (config_path / "token").read_text(encoding="utf-8").strip()
        except FileNotFoundError:
            pass
    if not re.fullmatch(r"[A-Za-z0-9._~-]+", session):
        raise ValueError("Set AOC_SESSION to your Advent of Code session cookie, or save it in ~/.config/aocd/token.")
    return session


def download_input(day):
    headers = {
        "Cookie": f"session={session_cookie()}",
        "User-Agent": USER_AGENT,
    }
    with closing(HTTPSConnection(AOC_HOST, timeout=15)) as connection:
        connection.request("GET", f"/{YEAR}/day/{day}/input", headers=headers)
        response = connection.getresponse()
        if response.status in (302, 303, 400, 401, 403):
            raise ValueError("Advent of Code rejected your session. Refresh your session cookie and retry.")
        if response.status != 200:
            raise ValueError(f"Advent of Code returned HTTP {response.status} for day {day}.")
        content_type = response.getheader("Content-Type", "").split(";", 1)[0].strip().lower()
        data = response.read()
        if content_type != "text/plain" or not data.strip():
            raise ValueError("Advent of Code did not return plain-text puzzle input.")
        return data


def has_input(path):
    try:
        return path.stat().st_size > 0
    except FileNotFoundError:
        return False


def fetch_input(base_path, day):
    target = base_path / f"day{day:02d}" / "input.txt"
    if not has_input(target):
        data = download_input(day)
        with NamedTemporaryFile(dir=target.parent, prefix=".aoc-input-", delete=False) as file:
            temporary = Path(file.name)
            try:
                file.write(data)
                file.close()
                if not has_input(target):
                    temporary.replace(target)
                    print(f"Saved {target.relative_to(base_path)}")
                    return
            finally:
                temporary.unlink(missing_ok=True)
    print(f"Kept existing {target.relative_to(base_path)}")


def main():
    parser = argparse.ArgumentParser(description="Create an Advent of Code day folder and fetch its input.")
    parser.add_argument("--fetch", nargs="?", const="today", metavar="DAY",
                        help="fetch the latest released input, or specify a day number")
    args = parser.parse_args()
    now = datetime.now(AOC_TIMEZONE)
    latest = sum(now >= datetime(YEAR, 12, day, tzinfo=AOC_TIMEZONE) for day in range(1, LAST_DAY + 1))
    try:
        if args.fetch is None:
            day = int(get_next_day(BASE_PATH))
            if day > LAST_DAY:
                raise ValueError(f"All {LAST_DAY} event days already have folders.")
            build_new_day(BASE_PATH, f"{day:02d}")
            if day > latest:
                print(f"Day {day} is unreleased. Run --fetch {day} after it unlocks.")
                return 0
        else:
            day = latest if args.fetch == "today" else int(args.fetch)
            if not 1 <= day <= latest:
                raise ValueError(f"No input is available yet for the requested day in {YEAR}.")
            if not (BASE_PATH / f"day{day:02d}").is_dir():
                build_new_day(BASE_PATH, f"{day:02d}")
        fetch_input(BASE_PATH, day)
    except (ValueError, OSError, HTTPException) as error:
        print(f"Input setup: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
