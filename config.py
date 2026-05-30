import os

class Config:
    DEBUG = True

    API_CCAA = "https://energia.serviciosmin.gob.es/ServiciosRestCarburantes/PreciosCarburantes/EstacionesTerrestres/FiltroCCAAProducto/{ccaa}/{producto}"
    API_POSTES = "https://energia.serviciosmin.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/PostesMaritimos/FiltroProvincia/{provincia}"
    API_PRECIOS = "https://energia.serviciosmin.gob.es/ServiciosRESTCarburantes/PreciosCarburantes/EstacionesTerrestresHist/FiltroProvinciaProducto/{fecha}/{provincia}/{producto}"
  
config = Config()
