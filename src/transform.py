def aplanar_evento(evento):
    props = evento["properties"]
    return {"id": evento["id"], "magnitud": props["mag"], "lugar": props["place"]}
