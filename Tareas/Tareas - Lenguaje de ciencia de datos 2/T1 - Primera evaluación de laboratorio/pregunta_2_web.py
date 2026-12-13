from pathlib import Path
import os
import time
import logging
import pandas as pd
import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

base = Path(__file__).resolve().parent
carpeta = base / "resultados" / "pregunta_2"
carpeta.mkdir(parents=True, exist_ok=True)
logging.basicConfig(filename=carpeta / "ejecucion.log", level=logging.INFO)
respuesta = requests.get("https://peru21.pe/ultimas-noticias/", timeout=30,
    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36", "Accept-Language": "es-PE,es;q=0.9"})
soup = BeautifulSoup(respuesta.content, "html.parser")
titulares = [h.get_text(" ", strip=True) for h in soup.select("h2, h3")
             if h.find("a", href=True) or h.find_parent("a", href=True)]
for numero, titular in enumerate(titulares, 1):
    print(f"{numero}. {titular}")
pd.DataFrame({"titular": titulares}).to_csv(carpeta / "titulares.csv", index=False)
logging.info("Titulares extraídos: %s", len(titulares))
time.sleep(3)

# Formulario equivalente permitido por la consigna: USD a PEN.
os.environ["SE_CACHE_PATH"] = str(base / ".cache" / "selenium")
opciones = webdriver.ChromeOptions()
opciones.add_argument("--headless=new")
opciones.add_argument("--window-size=1365,1000")
driver = webdriver.Chrome(options=opciones)
driver.get("https://www.unitconverters.net/currency/usd-to-pen.htm")
espera = WebDriverWait(driver, 20)
espera.until(EC.element_to_be_clickable((By.ID, "ucfrom"))).send_keys("100")
espera.until(EC.element_to_be_clickable(
    (By.CSS_SELECTOR, "input[value='Convert']"))).click()
print(espera.until(lambda d: d.find_element(By.ID, "ucresult").text))
driver.save_screenshot(str(carpeta / "tipo_cambio.png"))
logging.info("Conversión USD a PEN y captura guardadas")
driver.quit()
