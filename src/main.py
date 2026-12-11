from extract import extraer
from transform import aplanar_evento

"""logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)"""

data = extraer("2026-01-01", "2026-01-02", 4)
sismo_1 = aplanar_evento(data[0])
# evento_1 = data[0]
# props = evento_1["properties"]

# sismo_1 = {"id": evento_1["id"], "magnitud": props["mag"], "lugar": props["place"]}
# continuar con otras props

print(sismo_1)
