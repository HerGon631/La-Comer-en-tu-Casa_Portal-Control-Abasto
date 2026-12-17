```python
import os
import json
import re

# Diccionario para convertir nombres de carpeta a títulos ejecutivos limpios
TITULOS_CARPETA = {
    "venta_division": ("Venta por División", "$"),
    "venta_seccion": ("Venta por Sección", "$"),
    "venta_categoria": ("Venta por Categoría", "$"),
    "venta_diaria": ("Venta Diaria", "$"),
    "venta_cp": ("Venta por Código Postal", "$"),
    "venta_gral": ("Venta General", "$"),
    "venta_membresia": ("Venta por Membresía", "$"),
    "tipo_pedidos": ("Tipo de Pedidos", ""),
    "importe": ("Top Artículos (Importe)", "$"),
    "unidades": ("Top Artículos (Unidades)", ""),
    "armadores": ("Productividad Armadores", ""),
    "repartidores": ("Productividad Repartidores", ""),
    "con_sustituto": ("Abasto con Sustituto", "%"),
    "sin_sustituto": ("Abasto sin Sustituto", "%"),
    "armado": ("Puntualidad Armado", "%"),
    "cobro": ("Puntualidad Cobro", "%"),
    "entrega_domicilio": ("Puntualidad Entrega a Domicilio", "%"),
    "entrega_tienda": ("Puntualidad Entrega en Tienda", "%"),
}

MESES = [
    "enero", "febrero", "marzo", "abril", "mayo", "junio",
    "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
]

def detectar_periodo(ruta_relativa: str) -> str:
    lower = ruta_relativa.lower()
    match_anio = re.search(r"data_(\d{4})", lower)
    anio = match_anio.group(1) if match_anio else "2026"
    for mes in MESES:
        if mes in lower:
            return f"{mes.capitalize()} {anio}"
    return anio

def generar_manifest():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    archivos_manifest = []

    for root, _, files in os.walk(base_dir):
        for nombre in sorted(files):
            if not nombre.lower().endswith((".csv", ".cvs")):
                continue
            ruta_abs = os.path.join(root, nombre)
            # Omitir archivos vacíos o de solo cabecera (<= 30 bytes, como los ranking de 14 bytes)
            if os.path.getsize(ruta_abs) <= 30:
                continue

            ruta_rel = os.path.relpath(ruta_abs, base_dir).replace("\\", "/")
            carpeta_padre = os.path.basename(root).lower()
            titulo, unidad = TITULOS_CARPETA.get(
                carpeta_padre,
                (carpeta_padre.replace("_", " ").title(), "")
            )
            periodo = detectar_periodo(ruta_rel)

            archivos_manifest.append({
                "archivo": ruta_rel,
                "titulo": titulo,
                "periodo": periodo,
                "unidad": unidad
            })

    salida = os.path.join(base_dir, "manifest.json")
    with open(salida, "w", encoding="utf-8") as f:
        json.dump({"archivos": archivos_manifest}, f, ensure_ascii=False, indent=2)

    print(f"manifest.json generado con {len(archivos_manifest)} archivos válidos.")

if __name__ == "__main__":
    generar_manifest()
```