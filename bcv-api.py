from fastapi import FastAPI
import requests
from bs4 import BeautifulSoup
import urllib3

# Desactivar advertencias de certificados inseguros (común en el sitio del BCV)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = FastAPI()

@app.get("/")
def home():
    return {"mensaje": "API Dólar BCV activa. Ve a /dolar"}

@app.get("/dolar")
def obtener_dolar():
    url = "https://www.bcv.org.ve/"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    try:
        # verify=False es necesario porque el SSL del BCV suele fallar
        response = requests.get(url, headers=headers, verify=False, timeout=10)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # El BCV usa IDs específicos para cada moneda
        tasa = soup.find('div', id='dolar').find('strong').text.strip()
        
        return {
            "moneda": "USD",
            "tasa": tasa.replace(',', '.'),
            "fuente": "Banco Central de Venezuela"
        }
    except Exception as e:
        return {"error": "No se pudo conectar con el BCV", "detalle": str(e)}