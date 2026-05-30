
import requests
from config import config

def obtener_estaciones_por_comunidad(comunidad):
    # Mapeo nombre → ID CCAA
    codigos_ccaa = {
        "andalucia": "01",
        "aragon": "02",
        "asturias": "03",
        "baleares": "04",
        "canarias": "05",
        "cantabria": "06",
        "castilla-la mancha": "07",
        "castilla y leon": "08",
        "cataluña": "09",
        "ceuta": "18",
        "comunidad valenciana": "10",
        "extremadura": "11",
        "galicia": "12",
        "la rioja": "13",
        "madrid": "14",
        "melilla": "19",
        "murcia": "15",
        "navarra": "16",
        "pais vasco": "17"
    }

    comunidad_normalizada = comunidad.lower().strip()
    id_ccaa = codigos_ccaa[comunidad_normalizada]

    # Producto por defecto: Gasolina 95 E5
    id_producto = "1"
    print("comunidad:",id_ccaa)

    url = config.API_CCAA.format(ccaa=id_ccaa,producto=id_producto)

    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        datos = respuesta.json()
        print("🔑 Claves del JSON:", list(datos.keys()))
        return datos.get("ListaEESSPrecio", [])

    except Exception as e:
        return {"error": str(e)}

