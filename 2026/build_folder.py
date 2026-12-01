import re
import shutil
from pathlib import Path


def get_next_day(base_path):
    """Find the next day number based on existing day directories."""
    days = [
        int(folder.name[3:])
        for folder in base_path.iterdir()
        if folder.is_dir() and re.fullmatch(r"day[0-9]+", folder.name)
    ]
    return f"{max(days, default=0) + 1:02d}"


def build_new_day():
    base_path = Path(__file__).resolve().parent
    next_day = get_next_day(base_path)
    new_folder = base_path / f"day{next_day}"
    shutil.copytree(base_path / "day00_template", new_folder)

    script = new_folder / f"day{next_day}.py"
    (new_folder / "day00.py").rename(script)
    content = script.read_text(encoding="utf-8")
    content = re.sub(r"^day\s*=\s*['\"]00['\"]", f"day = '{next_day}'", content, flags=re.MULTILINE)
    script.write_text(content, encoding="utf-8")

    print(f"Created {new_folder.name}/{script.name}")


if __name__ == "__main__":
    build_new_day()
