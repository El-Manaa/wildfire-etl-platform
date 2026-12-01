from duckdb import DuckDBPyConnection
from polars import Schema
from transform.transformation_functions import (
    satellite_name_id,
    int_to_time,
    get_countries_rg
)
from pathlib import Path
from polars import (
    LazyFrame, col, UInt8, UInt16, UInt32,
    Time, struct, Struct, String
)

def get_lazyframe(conn: DuckDBPyConnection) -> LazyFrame:
    conn.load_extension('spatial')
    return conn.sql(
        query = Path("dbc/gf_macro.sql").read_text(),
        params=('2026-11-27',)
    ).pl(lazy=True)



# DATE DIM
def make_date_dim(lf: LazyFrame) -> LazyFrame:
    return lf.select(date=col.ACQ_DATE.dt.date()).with_columns(
        date_id = col.date.dt.strftime("%y%m%d").cast(UInt32),
        day = col.date.dt.day().cast(UInt8),
        month = col.date.dt.month().cast(UInt8),
        year = col.date.dt.year().cast(UInt16)
    )



# TIME DIM
def make_time_dim(lf: LazyFrame) -> LazyFrame:
    return lf.select(
        time_id = col.ACQ_TIME.cast(UInt16),
        daynight = col.DAYNIGHT
    ).with_columns(
        time = col.time_id.map_elements(int_to_time, return_dtype=Time)
    ).with_columns(
        hour = col.time.dt.hour().cast(UInt8),
        minute = col.time.dt.minute().cast(UInt8)
    )



# SAT DIM
SAT_STRUCT = Struct({
    "name": String,
    "id": UInt8
})

def make_sat_dim(lf: LazyFrame) -> LazyFrame:
    return lf.select(
        code=col.SATELLITE
    ).filter(col.code.is_in(('N20', 'N21'))).unique().with_columns(
        name_id = col.code.map_elements(
            function=satellite_name_id,
            return_dtype=SAT_STRUCT
        )
    ).unnest("name_id")



# REG DIM
REG_STRUCT = Struct({
    'state': String,
    'country': String,
    'country_code': String 
})


def make_reg_dim(lf: LazyFrame) -> LazyFrame:
    return lf.select(
        latitude=col.LATITUDE,
        longitude=col.LONGITUDE
    ).unique().with_columns(
        url = struct("longitude","latitude")
            .map_batches(get_countries_rg, return_dtype=REG_STRUCT)
    ).unnest("url")



# HOTSPOT FACT
def make_hotspot_fact(lf: LazyFrame) -> LazyFrame:
    return lf.select(
        temperature=(col.BRIGHT_TI4 - 273.15).round(2),
        frp=col.FRP,
        scan=col.SCAN,
        track=col.TRACK,
        version=col.VERSION,
        latitude=col.LATITUDE,
        longitude=col.LONGITUDE,
        time_id=col.ACQ_TIME,
        date_id=col.ACQ_DATE.dt.strftime("%y%m%d").cast(UInt32),
        sat_id=col.SATELLITE.map_elements(
            lambda x: satellite_name_id(x)['id'],
            return_dtype=UInt8
        )
    )

# ALL TABLES
def prepare_all_tables(lf: LazyFrame):
    for table in ('date_dim','time_dim','sat_dim','reg_dim','hotspot_fact'):
        yield (table, eval(f'make_{table}')(lf))
