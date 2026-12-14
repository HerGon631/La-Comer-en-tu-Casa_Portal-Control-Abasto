import json
from pathlib import Path

carpeta_data = Path("data")
archivos_csv = sorted(
    str(ruta.as_posix()) for ruta in carpeta_data.rglob("*.csv")
)

inventario = {
    "total_archivos": len(archivos_csv),
    "archivos": archivos_csv
}

(carpeta_data / "manifest.json").write_text(
    json.dumps(inventario, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print("Listo: se creó data/manifest.json con", len(archivos_csv), "archivos.")
