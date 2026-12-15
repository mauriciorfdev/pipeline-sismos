from datetime import UTC, datetime


def aplanar_evento(evento):
    props = evento["properties"]  # props object
    long, lat, prof = evento["geometry"]["coordinates"]
    return {
        "id": evento["id"],
        "magnitud": props["mag"],
        "lugar": props["place"],
        "fecha": datetime.fromtimestamp(props["time"] / 1000, tz=UTC),
        "latitud": lat,
        "longitud": long,
        "profundidad_km": prof,
    }
