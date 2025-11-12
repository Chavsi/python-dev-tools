import os
import re

# Carpeta base a escanear
TEMPLATE_DIR = "./templates"

# Patrones a buscar
PATTERNS = {
    "<script>": re.compile(r"<script[^>]*>.*?</script>", re.DOTALL),
    "style=\"": re.compile(r'style\s*=\s*["\'].*?["\']'),
    "inline style block": re.compile(r"<style[^>]*>.*?</style>", re.DOTALL),
    "onclick=": re.compile(r'onclick\s*=\s*["\'].*?["\']'),
    "onload=": re.compile(r'onload\s*=\s*["\'].*?["\']'),
    "onmouseover=": re.compile(r'onmouseover\s*=\s*["\'].*?["\']'),
}

EXCLUDE_SNIPPETS = [
    "url_for('static'",
    'url_for("static"',
]

def scan_templates(directory):
    for root, _, files in os.walk(directory):
        for file in files:
            if file.endswith(".html"):
                full_path = os.path.join(root, file)
                with open(full_path, "r", encoding="utf-8") as f:
                    content = f.read()
                    for label, pattern in PATTERNS.items():
                        matches = pattern.findall(content)
                        filtered_matches = []
                        for match in matches:
                            # Ignora si contiene referencia a static
                            if any(excl in match for excl in EXCLUDE_SNIPPETS):
                                continue
                            filtered_matches.append(match)

                        if filtered_matches:
                            print(f"\n⚠️  {len(filtered_matches)} riesgo(s) de tipo '{label}' en: {full_path}")
                            for match in filtered_matches:
                                preview = match.strip().replace('\n', ' ')
                                print("  →", preview[:80] + ("..." if len(preview) > 80 else ""))

if __name__ == "__main__":
    print(f"🔍 Escaneando plantilla en: {TEMPLATE_DIR}")
    scan_templates(TEMPLATE_DIR)
