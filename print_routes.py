# Ejecuta:  python tools/print_routes.py
from app import create_app

app = create_app()

with app.app_context():
    for r in sorted(app.url_map.iter_rules(), key=lambda x: x.rule):
        methods = ",".join(sorted(m for m in r.methods if m not in ("HEAD", "OPTIONS")))
        print(f"{methods:10} {r.endpoint:25} -> {r.rule}")
