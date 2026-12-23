-- Verificación con CTE 
-- SELECT COUNT(*) debe ser igual a la suma de los dias

WITH por_dia AS (
SELECT fecha::date as dia, COUNT(*) as sismos
FROM sismos
GROUP BY dia
)
SELECT SUM(sismos) FROM por_dia;