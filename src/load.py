import logging
import os

import psycopg
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

UPSERT = """
INSERT INTO sismos (id, magnitud, lugar, fecha, latitud, longitud, profundidad_km)
VALUES (%(id)s, %(magnitud)s, %(lugar)s, %(fecha)s, %(latitud)s, %(longitud)s, %(profundidad_km)s)
ON CONFLICT (id) DO UPDATE SET
 magnitud   = EXCLUDED.magnitud,
 lugar   = EXCLUDED.lugar,
 fecha   = EXCLUDED.fecha,
 latitud   = EXCLUDED.latitud,
 longitud   = EXCLUDED.longitud,
 profundidad_km   = EXCLUDED.profundidad_km
"""


def conectar():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    )


def cargar(sismos):
    with conectar() as conn, conn.cursor() as cur:
        cur.executemany(UPSERT, sismos)
    logger.info("Cargados %d sismos", len(sismos))
    return len(sismos)
