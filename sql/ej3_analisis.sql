-- Los 5 días con más sismos
SELECT fecha::date as dia, COUNT(*) AS sismos
FROM sismos
GROUP BY dia
ORDER BY sismos DESC, dia
LIMIT 5;