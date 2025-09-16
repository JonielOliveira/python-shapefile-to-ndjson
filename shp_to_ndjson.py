import os
import json
import geopandas as gpd
from shapely.geometry import mapping
import pandas as pd

# Lista de camadas a processar
layers = [
    {"dir": "AREA_IMOVEL_PROJETO", "shp": "Imoveis_Rurais_Projeto.shp", "ndjson": "Imoveis_Rurais_Projeto.ndjson"},
    {"dir": "AREA_PROJETO", "shp": "Area_Projeto.shp", "ndjson": "Area_Projeto.ndjson"},
    {"dir": "ROTAS_PROJETO", "shp": "Rotas_Projeto.shp", "ndjson": "Rotas_Projeto.ndjson"}
]

# Criar diretório de saída se não existir
os.makedirs("output", exist_ok=True)

for layer in layers:
    print(f"➡️ Processando {layer['shp']} ...")

    # 1) Caminho completo do shapefile
    base_dir = os.path.join("source", layer["dir"])
    shapefile = os.path.join(base_dir, layer["shp"])
    gdf = gpd.read_file(shapefile)

    # 2) Definir CRS (Coordinate Reference System) se necessário
    if gdf.crs is None:
        gdf = gdf.set_crs(epsg=4326)
        print("⚠️ CRS não definido, assumido EPSG:4326")
    else:
        print(f"🗃️ CRS original: {gdf.crs}")

    # 3) Reprojetar para WGS84
    gdf = gdf.to_crs(epsg=4326)

    # 4) Gerar NDJSON (um Feature por linha)
    output_file = os.path.join("output", layer["ndjson"])

    with open(output_file, "w", encoding="utf-8") as f:
        for _, row in gdf.iterrows():
            geom = row.geometry
            geometry = None
            if geom is not None and not geom.is_empty:
                geometry = mapping(geom)

            # Substituir NaN por None
            props = row.drop(labels=["geometry"])
            props = props.where(~pd.isna(props), other=None).to_dict()

            feature = {
                "type": "Feature",
                "geometry": geometry,
                "properties": props
            }
            f.write(json.dumps(feature, ensure_ascii=False) + "\n")

    print(f"✅ Arquivo NDJSON gerado: {output_file}\n")
