load spatial;
select * exclude(geom, ogc_fid,  confidence)
from st_read(
    '/vsizip/vsiduckdb-s3://firms-zip/MODIS_C6_1_Global_24h_2026-09-23.zip' --'/MODIS_C6_1_Global_24h.shp'
    -- '/vsizip/test.zip/MODIS_C6_1_Global_24h.shp'
    -- format(
    --     -- '/vsizip/minio_c/downloaded-zip/ZIP_{}.zip/J1_VIIRS_C2_Global_24h.zip/J1_VIIRS_C2_Global_24h.shp',
    --     date(now())
    -- )
)

