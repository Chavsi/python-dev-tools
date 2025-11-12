import os

# CONFIGURACIÓN
objetivo = "word"  # Palabra a buscar
raiz = "C:/project_root/"       # Ruta raíz donde empieza la búsqueda (ej. "../", ".", "C:/project_root/")
extensiones = (".py", ".html", ".js", ".json", ".txt", ".md", ".css")
ignorar_archivos = {".env", "find_word.py"}  # Archivos exactos a ignorar
ignorar_carpetas = {"venv", "env", "__pycache__", ".git", ".idea", ".vscode"}

def buscar_word(raiz_path):
    print(f"🔍 Buscando referencias a '{objetivo}' en: {os.path.abspath(raiz_path)}\n")
    encontrados = []

    for ruta, carpetas, archivos in os.walk(raiz_path):
        # Filtrar carpetas ignoradas (modifica la lista in-place)
        carpetas[:] = [c for c in carpetas if c not in ignorar_carpetas]

        for archivo in archivos:
            if archivo in ignorar_archivos or not archivo.endswith(extensiones):
                continue

            archivo_path = os.path.join(ruta, archivo)
            try:
                with open(archivo_path, "r", encoding="utf-8") as f:
                    for i, linea in enumerate(f, start=1):
                        if objetivo in linea:
                            encontrados.append((archivo_path, i, linea.strip()))
            except (UnicodeDecodeError, PermissionError):
                continue

    if not encontrados:
        print("✅ No se encontraron referencias.")
    else:
        for archivo, linea_num, linea_texto in encontrados:
            print(f"📄 {archivo} (línea {linea_num}): {linea_texto}")

if __name__ == "__main__":
    buscar_word(raiz)
