SELECT fecha::date AS dia, count(*) as sismos, ROUND(AVG(magnitud), 2) as magn_prom
FROM sismos
GROUP BY dia
ORDER BY dia;
/* Cantidad de sismos por día y su promedio */
/* 31 rows */