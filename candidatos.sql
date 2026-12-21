SELECT
    cuenta,
    datetime((CAST(strftime('%s', fecha_utc) AS INTEGER) / 900) * 900, 'unixepoch') AS inicio_ventana_utc,
    COUNT(*) AS fallos
FROM eventos
WHERE resultado = 'fallo'
GROUP BY cuenta, (CAST(strftime('%s', fecha_utc) AS INTEGER) / 900) * 900
HAVING COUNT(*) >= 3
ORDER BY inicio_ventana_utc, cuenta;
