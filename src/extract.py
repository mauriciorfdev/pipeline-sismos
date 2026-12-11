import logging

import requests

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"

logger = logging.getLogger(__name__)


def extraer(inicio, fin, magnitud_min):
    logger.info("Extrayendo sismos entre %s y %s", inicio, fin)
    params = {
        "format": "geojson",
        "starttime": inicio,
        "endtime": fin,
        "minmagnitude": magnitud_min,
    }
    resp = requests.get(URL, params, timeout=1)
    resp.raise_for_status()
    eventos = resp.json()["features"]
    logger.info("Descargados %d sismos", len(eventos))
    return eventos


# data = extraer("2026-01-01", "2026-01-02", 4)  # len(data) -> 45
# print(data[0].keys())  # type, properties, geometry, id
# print(data[0].values())
# print(json.dumps(data[0], indent=4))
