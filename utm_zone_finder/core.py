# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
import math

def zone(longitude,latitude):
    lon=float(longitude);lat=float(latitude)
    if not math.isfinite(lon) or not math.isfinite(lat) or not -180<=lon<=180 or not -80<=lat<=84:raise ValueError('UTM input requires longitude -180..180 and latitude -80..84.')
    number=min(60,int((lon+180)//6)+1)
    if 56<=lat<64 and 3<=lon<12:number=32
    if 72<=lat<=84 and 0<=lon<42:
        number=31 if lon<9 else 33 if lon<21 else 35 if lon<33 else 37
    hemisphere='north' if lat>=0 else 'south';band='CDEFGHJKLMNPQRSTUVWX'[min(19,int((lat+80)//8))]
    return {'zone':number,'hemisphere':hemisphere,'band':band,'epsg':(32600 if lat>=0 else 32700)+number}

def locate(rows):return [{**row,**zone(row['longitude'],row['latitude'])} for row in rows]
