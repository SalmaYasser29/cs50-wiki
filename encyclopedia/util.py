# encyclopedia/util.py
import os
import re

ENTRIES_DIR = os.path.join(os.path.dirname(__file__), "entries")

def list_entries():
    """
    Return a sorted list of entry names (without .md extension).
    """
    filenames = []
    if not os.path.isdir(ENTRIES_DIR):
        os.makedirs(ENTRIES_DIR)
    for fn in os.listdir(ENTRIES_DIR):
        if fn.endswith(".md"):
            filenames.append(re.sub(r"\.md$", "", fn))
    return sorted(filenames, key=lambda s: s.lower())

def get_entry(title):
    """
    Return content of entry (string) or None if not found.
    """
    try:
        with open(os.path.join(ENTRIES_DIR, f"{title}.md"), "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return None

def save_entry(title, content):
    """
    Save content (string) to a file entries/<title>.md (overwrites if exists).
    """
    if not os.path.isdir(ENTRIES_DIR):
        os.makedirs(ENTRIES_DIR)
    with open(os.path.join(ENTRIES_DIR, f"{title}.md"), "w", encoding="utf-8") as f:
        f.write(content)


def delete_entry(title):
    """
    Delete an entry file if it exists.
    """
    import os
    filepath = os.path.join(ENTRIES_DIR, f"{title}.md")
    if os.path.exists(filepath):
        os.remove(filepath)
        return True
    return False
