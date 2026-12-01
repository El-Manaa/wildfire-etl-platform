select * exclude(geom, ogc_fid, bright_ti5, confidence)
from st_read(
        format(
            '/vsizip/minio_c/downloaded-zip/ZIP_{}/J1_VIIRS_C2_Global_24h.zip/J1_VIIRS_C2_Global_24h.shp',
            $1
        )
    )
union
select * exclude(geom, ogc_fid, bright_ti5, confidence)
from st_read(
    format(
        '/vsizip/minio_c/downloaded-zip/ZIP_{}/J2_VIIRS_C2_Global_24h.zip/J2_VIIRS_C2_Global_24h.shp',
        $1
    )
);

