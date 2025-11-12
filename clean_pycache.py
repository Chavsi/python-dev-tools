import os
import shutil

# CONFIGURACIÓN
ruta_base = "C:/project_root/"  # Puedes poner ".", "../", o una ruta absoluta si prefieres "C:/project_root/"

def remove_pycache(start_path):
    count = 0
    print(f"🔎 Buscando '__pycache__' en: {os.path.abspath(start_path)}\n")
    for root, dirs, _ in os.walk(start_path):
        for d in dirs:
            if d == "__pycache__":
                full_path = os.path.join(root, d)
                try:
                    shutil.rmtree(full_path)
                    print(f"🧹 Eliminado: {full_path}")
                    count += 1
                except Exception as e:
                    print(f"⚠️ Error eliminando {full_path}: {e}")
    print(f"\n✅ Limpieza completada. {count} carpetas __pycache__ eliminadas.")

if __name__ == "__main__":
    remove_pycache(ruta_base)

