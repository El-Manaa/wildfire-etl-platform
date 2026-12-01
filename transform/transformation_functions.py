from pycountry.db import Country
from pycountry import countries
from reverse_geocoder import search as rg_search
from polars import Series
from datetime import time

# TIME DIM
def int_to_time(n: int) -> time:
    """
        n = 234 -> 02:34
        n = 52 -> 00:52
    """
    return time(hour=n//100, minute=n%100)

# SATELLITE DIM
def satellite_name_id(code: str) -> dict[str, [str, int]]:
    match code:
        case 'N20' :
            return {"name": 'NOAA-20', "id": 1}
        case 'N21' :
            return {"name": 'NOAA-21', "id": 2}
        case _:
            return {"name": '', "id": 0}


# REGION DIM
def get_country_name(x: Country) -> str:
    try:
        return x.common_name
    except AttributeError:
        return x.name

def get_countries_rg(xys: Series) -> Series:
    coords = tuple(zip(xys.struct.field('latitude'), xys.struct.field('longitude')))
    values = tuple(
        {
            "state": c['admin1'],
            "country": (
                next(get_country_name(x) for x in countries if x.alpha_2 == c['cc'])
                if c['cc'] != 'XK'
                else 'Kosovo'
            ),
            "country_code": (
                next(x.alpha_3 for x in countries if x.alpha_2 == c['cc'])
                if c['cc'] != 'XK'
                else 'XKK'
            )
        } for c in rg_search(coords, mode=1, verbose=False)
    )
    return Series(values=values)

