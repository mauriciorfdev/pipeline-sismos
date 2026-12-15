SELECT fecha::date AS dia, AVG(magnitud), count(id)
FROM sismos
GROUP BY dia;