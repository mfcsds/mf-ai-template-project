import re
import sys

slug = "{{ cookiecutter.project_slug }}"

if not re.fullmatch(r"[a-z_][a-z0-9_]*", slug):
    print(f"ERROR: '{slug}' bukan nama modul Python yang valid.")
    sys.exit(1)