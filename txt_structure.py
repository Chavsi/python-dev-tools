import os

def generate_tree(directory, ignore=None, output_file="structure.txt"):
    if ignore is None:
        ignore = ["__pycache__", "env", ".git", ".vscode", "migrations", "postgres"]

    with open(output_file, "w", encoding="utf-8") as f:
        for root, dirs, files in os.walk(directory):
            dirs[:] = [d for d in dirs if d not in ignore]
            level = root.replace(directory, "").count(os.sep)
            indent = " " * 4 * level
            f.write(f"{indent}{os.path.basename(root)}/\n")
            subindent = " " * 4 * (level + 1)
            for file in files:
                f.write(f"{subindent}{file}\n")

generate_tree(".", ignore=["__pycache__", "env", ".git", ".vscode", "migrations", "postgres"])
print("📂 Archivo 'estructura.txt' generado. Envíamelo para revisar.")
