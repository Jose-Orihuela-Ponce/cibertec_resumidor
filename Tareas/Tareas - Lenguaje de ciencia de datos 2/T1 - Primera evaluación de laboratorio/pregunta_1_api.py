from pathlib import Path
import pandas as pd
import requests

# Token de la cuenta pública de demostración.
login = requests.post("https://fakestoreapi.com/auth/login",
    json={"username": "johnd", "password": "m38rmF$"}, timeout=30)
token = login.json()["token"]
respuesta = requests.get("https://fakestoreapi.com/products",
    headers={"Authorization": f"Bearer {token}"}, timeout=30)
print("Estado HTTP:", respuesta.status_code)

df = pd.json_normalize(respuesta.json())[["id", "title", "price", "category", "image"]]
df = df.rename(columns={"title": "nombre"})
df["price"] = df["price"].astype(float)
carpeta = Path(__file__).resolve().parent / "resultados" / "pregunta_1"
carpeta.mkdir(parents=True, exist_ok=True)
df.to_parquet(carpeta / "productos.parquet", index=False)
print(df.to_string(index=False))
