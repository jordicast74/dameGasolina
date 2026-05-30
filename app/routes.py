from flask import render_template, request
from app import app
from app.services import api_estaciones, api_postes, api_precios


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/estaciones", methods=["GET"])
def estaciones():
    comunidad = request.args.get("comunidad")
    estaciones = None
    if comunidad:
        estaciones = api_estaciones.obtener_estaciones_por_comunidad(comunidad)
    return render_template("estaciones.html", comunidad=comunidad, estaciones=estaciones)


@app.route("/postes", methods=["GET"])
def postes():
    provincia = request.args.get("provincia")
    postes = None
    if provincia:
        postes = api_postes.obtener_postes_por_provincia(provincia)
    return render_template("postes.html", provincia=provincia, postes=postes)


@app.route("/precios", methods=["GET"])
def precios():
    provincia = request.args.get("provincia")
    fecha = request.args.get("fecha")
    producto = request.args.get("producto")
    precios = None
    if provincia and fecha and producto:
        precios = api_precios.obtener_precios(provincia, fecha, producto)
    return render_template(
        "precios.html",
        provincia=provincia,
        fecha=fecha,
        producto=producto,
        precios=precios,
    )
