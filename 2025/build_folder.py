import os
import shutil
import re

def get_next_day(base_path="2025"):
    """Find the next available day number based on existing directories."""
    days = []
    for name in os.listdir(base_path):
        if name.startswith("day") and name[3:].isdigit():
            days.append(int(name[3:]))
    next_day = max(days) + 1 if days else 0
    return f"{next_day:02d}"

def build_new_day(base_path="2025", template_name="day00_template"):
    next_day = get_next_day(base_path)
    new_folder = os.path.join(base_path, f"day{next_day}")
    template_folder = os.path.join(base_path, template_name)

    # Copy entire folder
    shutil.copytree(template_folder, new_folder)

    # Rename and modify the python file
    old_py = os.path.join(new_folder, "day00.py")
    new_py = os.path.join(new_folder, f"day{next_day}.py")
    os.rename(old_py, new_py)

    # Update the day number inside the file
    with open(new_py, "r") as f:
        content = f.read()
    content = re.sub(r"day\s*=\s*['\"]\d{2}['\"]", f"day = '{next_day}'", content)
    with open(new_py, "w") as f:
        f.write(content)

    print(f"✅ Created {new_folder} with updated {os.path.basename(new_py)}")

if __name__ == "__main__":
    build_new_day()