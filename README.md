# Python Shapefile to NDJSON
Simple application to transform **Shapefile** into **NDJSON** (Newline Delimited JSON) using **Python + GeoPandas + Shapely + Pandas**.

---

## Prerequisites
- **Python 3.8+** installed (`python --version`).
- A Shapefile dataset (`.shp`, `.shx`, `.dbf`, `.prj`) inside the `source/` folder.

---

## 1) Create the virtual environment

In the project root, create an environment named `env`.

**Linux/macOS:**
```bash
python -m venv env
```

**Windows (PowerShell):**
```powershell
python -m venv env
```

---

## 2) Activate the virtual environment

**Linux/macOS (bash/zsh):**
```bash
source env/bin/activate
```

**Windows (PowerShell):**
```powershell
.\env\Scripts\Activate
```

**Windows (CMD):**
```cmd
env\Scripts\activate.bat
```

You’ll know it worked when you see something like:
```
(env) user@pc:~/python-shapefile-to-ndjson$
```

---

## 3) Install dependencies via `requirements.txt`

With the virtual environment **active**:
```bash
pip install -r requirements.txt
```

Minimal `requirements.txt` example:
```txt
geopandas
shapely
pandas
```

> :warning: On Windows, `geopandas` may require additional system packages.  
> Tip: using **conda** (`conda install -c conda-forge geopandas`) is often easier.

---

## 4) Organize the input files

Put your shapefiles inside the `source/` directory, e.g.:

```
source/
 ├─ AREA_IMOVEL_PROJETO/
 │   ├─ Imoveis_Rurais_Projeto.shp
 │   ├─ Imoveis_Rurais_Projeto.shx
 │   ├─ Imoveis_Rurais_Projeto.dbf
 │   └─ Imoveis_Rurais_Projeto.prj
 ├─ AREA_PROJETO/
 │   └─ Area_Projeto.shp ...
 └─ ROTAS_PROJETO/
     └─ Rotas_Projeto.shp ...
```

The output NDJSON files will be created inside an `output/` folder at the same level as `source/`.

---

## 5) Run the converter

Run the main script:
```bash
python shp_to_ndjson.py
```

Expected output (example):
```
➡️ Processando Imoveis_Rurais_Projeto.shp ...
🗃️ CRS original: EPSG:31983
✅ Arquivo NDJSON gerado: output/Imoveis_Rurais_Projeto.ndjson
```

---

## 6) Output format

The script generates **NDJSON** files, where each line is a valid GeoJSON `Feature`.  
Example:

```json
{"type": "Feature", "geometry": {"type": "Polygon", "coordinates": [[[-51.1053, -21.6942], ... ]]}, "properties": {"municipio": "Adamantina", "cod_estado": "SP"}}
```

---

## 7) Notes
- The script checks the **CRS** of the shapefile.  
  - If undefined, it assumes `EPSG:4326` (WGS84, latitude/longitude).  
  - Otherwise, it reprojects to `EPSG:4326` to ensure compatibility with mapping tools.
- NDJSON is great for **streaming** and **BigQuery**.  
- If you want to use with **Google Maps**, convert to **GeoJSON (FeatureCollection)** instead.

---

## 8) Deactivate the virtual environment

When finished:
```bash
deactivate
```

---
