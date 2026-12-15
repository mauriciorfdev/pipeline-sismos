# import logging

from extract import extraer
from load import cargar
from transform import aplanar_evento

# logging.basicConfig(
#    filename="etl.log",
#    level=logging.INFO,
#    format="%(asctime)s %(levelname)s %(name)s %(message)s",
# )

eventos = extraer("2026-01-01", "2026-01-02", 4)

sismos = [aplanar_evento(e) for e in eventos]
res = cargar(sismos)
print(res)
