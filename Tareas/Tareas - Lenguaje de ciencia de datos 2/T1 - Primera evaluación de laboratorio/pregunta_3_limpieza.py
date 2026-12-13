from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans

base = Path(__file__).resolve().parent
pd.DataFrame({"producto": [
    "Laptop Lenovo IdeaPad", "Laptop  Lenovo Ideapad",
    "Mouse inalámbrico", "Mouse  inalambrico",
    "Teclado mecánico RGB", "Teclado Mecanico  RGB"
]}).to_csv(base / "productos.csv", index=False)

df = pd.read_csv(base / "productos.csv")
df["producto"] = (df["producto"].fillna("").str.lower().str.strip()
                  .str.replace(r"\s+", " ", regex=True))
X = TfidfVectorizer(analyzer="char", ngram_range=(2, 4)).fit_transform(df["producto"])
print("Dimensiones:", X.shape)
modelo = KMeans(n_clusters=2, random_state=42)
df["cluster"] = modelo.fit_predict(X)
print("Inercia:", modelo.inertia_)
df = df.sort_values("cluster")
print(df.to_string(index=False))
print(df["cluster"].value_counts().sort_index())
carpeta = base / "resultados" / "pregunta_3"
carpeta.mkdir(parents=True, exist_ok=True)
df.to_csv(carpeta / "productos_clusterizados.csv", index=False)
