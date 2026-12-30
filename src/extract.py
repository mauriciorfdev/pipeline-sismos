import logging
from collections.abc import Iterator
from datetime import date, timedelta

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

URL = "https://earthquake.usgs.gov/fdsnws/event/1/query"
URL2 = "https://httpstat.us/503"

logger = logging.getLogger(__name__)


def rango_a_cargar(
    ultima: date | None, hoy: date, inicio_por_defecto: date
) -> tuple[date, date]:
    if ultima is None:
        return inicio_por_defecto, hoy
    return ultima - timedelta(days=1), hoy


def crear_sesion() -> requests.Session:
    reintentos = Retry(
        total=4,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
    )
    sesion = requests.Session()
    sesion.mount("https://", HTTPAdapter(max_retries=reintentos))
    return sesion


def ventanas(inicio: date, fin: date, dias: int = 7) -> Iterator[tuple[str, str]]:
    actual = inicio
    while actual < fin:
        siguiente = min(actual + timedelta(days=dias), fin)
        yield actual.isoformat(), siguiente.isoformat()
        actual = siguiente


def extraer(inicio: str, fin: str, magnitud_min: float = 4.0) -> list[dict]:
    logger.info("Extrayendo sismos entre %s y %s", inicio, fin)
    params = {
        "format": "geojson",
        "starttime": inicio,
        "endtime": fin,
        "minmagnitude": magnitud_min,
    }
    resp = crear_sesion().get(URL, params=params, timeout=30)
    resp.raise_for_status()
    eventos = resp.json()["features"]
    logger.info("Descargados %d sismos", len(eventos))
    return eventos


# data = extraer("2026-01-01", "2026-01-02", 4)  # len(data) -> 45
# print(data[0].keys())  # type, properties, geometry, id
# print(data[0].values())
# print(json.dumps(data[0], indent=4))
