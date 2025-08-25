import os
import re
from pathlib import Path

pat = re.compile(r'res://.*-([^-]+)')

# path="res://.godot/exported/133200997/export-bf165fa0e2913fd6b827b85076c6c54e-button_prompt_ascend.scn"
# path="res://scenes/button_prompts/button_prompt_ascend.tscn"

def modify_path(root, path):
    match = pat.match(path)
    if not match:
        return path
    file = match[1]
    base = Path(root).relative_to("merge")
    file = Path(file)
    # print(file, file.suffix)
    if file.suffix == ".scn":
        file = file.with_suffix(".tscn")
    if file.suffix == ".res":
        file = file.with_suffix(".tres")
    # print(base, file)
    path = f"res://{base}/{file}"
    return path

for root, _, files in os.walk("merge"):
    files.sort()
    for file in files:
        filepath = os.path.join(root, file)
        if not file.endswith(".remap"):
            continue

        print("Processing:", filepath)
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        new_lines = []
        for line in lines:
            if line.startswith("path="):
                path = line.split('=')[1].strip().strip('"')
                actual_path = modify_path(root, path)
                new_lines.append(f'path="{actual_path}"\n')
            else:
                new_lines.append(line)

        with open(filepath, "w", encoding="utf-8") as f:
            f.writelines(new_lines)
