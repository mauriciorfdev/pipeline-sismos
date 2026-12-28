-- Funciones Ventana
-- Obtener el sismo más fuerte de cada dia

SELECT fecha::date AS dia, id, magnitud, lugar
FROM (
  SELECT fecha::date AS dia, id, magnitud, lugar,
        ROW_NUMBER() OVER (
          PARTITION BY fecha::date
          ORDER BY magnitud
          DESC
        ) AS posicion
  FROM sismos
)t -- alias tabla virtual
WHERE posicion = 1
GROUP BY dia;
