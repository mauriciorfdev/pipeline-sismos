import logging
from datetime import date

from extract import extraer, ventanas
from load import cargar
from transform import aplanar_evento

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)


def main() -> None:
    for desde, hasta in ventanas(date(2026, 1, 1), date(2026, 2, 1)):
        eventos = extraer(desde, hasta, 4)
        cargados = cargar([aplanar_evento(e) for e in eventos])
        print(cargados)


if __name__ == "__main__":
    main()
