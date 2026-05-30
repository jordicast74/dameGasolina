import requests
from config import config

def obtener_precios(provincia, fecha, producto):
    codigos_provincias = {
        "alava": "01",
        "albacete": "02",
        "alicante": "03",
        "almeria": "04",
        "avila": "05",
        "badajoz": "06",
        "barcelona": "08",
        "burgos": "09",
        "caceres": "10",
        "cadiz": "11",
        "cantabria": "39",
        "castellon": "12",
        "ciudad real": "13",
        "cordoba": "14",
        "cuenca": "16",
        "girona": "17",
        "granada": "18",
        "guadalajara": "19",
        "guipuzcoa": "20",
        "huelva": "21",
        "huesca": "22",
        "illes balears": "07",
        "jaen": "23",
        "la coruña": "15",
        "la rioja": "26",
        "las palmas": "35",
        "leon": "24",
        "lleida": "25",
        "lugo": "27",
        "madrid": "28",
        "malaga": "29",
        "murcia": "30",
        "navarra": "31",
        "ourense": "32",
        "palencia": "34",
        "pontevedra": "36",
        "salamanca": "37",
        "segovia": "40",
        "sevilla": "41",
        "soria": "42",
        "tarragona": "43",
        "tenerife": "38",
        "teruel": "44",
        "toledo": "45",
        "valencia": "46",
        "valladolid": "47",
        "vizcaya": "48",
        "zamora": "49",
        "zaragoza": "50"
    }  

    provincia_normalizada = provincia.lower().strip()
    id_prov = codigos_provincias[provincia_normalizada]

    # Convertir fecha ISO (yyyy-mm-dd) a dd-mm-yyyy
    if fecha:
        partes = fecha.split("-")
        fecha = f"{partes[2]}-{partes[1]}-{partes[0]}"

    url = config.API_PRECIOS.format(fecha=fecha, provincia=id_prov, producto=producto)  

    try:
        print("entro al try")
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        datos = r.json()
        print("🔑 Claves del JSON:", list(datos.keys()))
        return datos.get("ListaEESSPrecio", [])
    except Exception as e:
        print("Error:", e)
        return []       
