import logging
from datetime import date

from extract import extraer, rango_a_cargar, ventanas
from load import cargar, ultima_fecha
from transform import aplanar_evento

logging.basicConfig(
    filename="etl.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

logger = logging.getLogger(__name__)


def main() -> None:
    ultima = ultima_fecha()
    desde, hasta = rango_a_cargar(ultima, date.today(), date(2026, 1, 1))
    logger.info("Rango a cargar: %s a %s", desde, hasta)

    for vent_desde, vent_hasta in ventanas(desde, hasta):
        eventos = extraer(vent_desde, vent_hasta, 4)
        cargados = cargar([aplanar_evento(e) for e in eventos])
        print(cargados)


if __name__ == "__main__":
    main()
