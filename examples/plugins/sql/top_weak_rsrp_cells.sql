-- Example RFeX GIS Community Edition Static Spatial SQL Query
SELECT site_id, cell_id, band, azimuth_deg, AVG(rsrp_dbm) AS mean_rsrp_dbm
FROM rf_sectors
WHERE rsrp_dbm < -105.0
GROUP BY site_id, cell_id, band, azimuth_deg
ORDER BY mean_rsrp_dbm ASC
LIMIT 50;
