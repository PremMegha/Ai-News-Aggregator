import os

PROJECT_ROOT = "."
OUTPUT_FILE = "PROJECT_DUMP.txt"

EXCLUDE_DIRS = {
    ".venv",
    "__pycache__",
    ".git",
    ".idea",
    ".vscode",
    "node_modules"
}

EXCLUDE_FILES = {
    "uv.lock",
    ".env"
}

def should_skip(path):
    for part in path.split(os.sep):
        if part in EXCLUDE_DIRS:
            return True
    return False

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    for root, dirs, files in os.walk(PROJECT_ROOT):
        if should_skip(root):
            continue

        for file in files:
            if file in EXCLUDE_FILES:
                continue

            if not file.endswith(".py"):
                continue

            full_path = os.path.join(root, file)
            rel_path = os.path.relpath(full_path, PROJECT_ROOT)

            out.write(f"\n===== FILE: {rel_path} =====\n\n")

            try:
                with open(full_path, "r", encoding="utf-8") as f:
                    out.write(f.read())
            except Exception as e:
                out.write(f"# ERROR READING FILE: {e}\n")

print("✅ Project exported to PROJECT_DUMP.txt")
