# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Open Tool contributors
"""Local file I/O. No network requests, telemetry, or account configuration."""
import csv,json,math
from pathlib import Path

def load_json(path):
    with open(path,encoding='utf-8-sig') as stream:return json.load(stream)

def load_csv(path):
    with open(path,encoding='utf-8-sig',newline='') as stream:
        reader=csv.DictReader(stream)
        fields=reader.fieldnames
        if not fields or len(fields)!=len(set(fields)) or any(not field for field in fields):raise ValueError('CSV requires unique, nonempty column names.')
        rows=[]
        for number,row in enumerate(reader,2):
            if None in row or any(value is None for value in row.values()):raise ValueError(f'CSV row {number} has an inconsistent column count.')
            rows.append(dict(row))
        return fields,rows

def output_path(path,overwrite=False):
    target=Path(path)
    if target.exists() and not overwrite:raise FileExistsError('Output exists; choose another path or use --overwrite explicitly.')
    if not target.parent.is_dir():raise ValueError('The output parent directory does not exist.')
    return target

def save_json(value,path,overwrite=False):
    text=json.dumps(value,ensure_ascii=False,allow_nan=False,indent=2,default=str)+'\n'
    if path=='-':print(text,end='')
    else:output_path(path,overwrite).write_text(text,encoding='utf-8')

def save_text(value,path,overwrite=False):
    if path=='-':print(value,end='' if value.endswith('\n') else '\n')
    else:output_path(path,overwrite).write_text(value,encoding='utf-8')

def save_csv(value,path,overwrite=False):
    fields,rows=value
    with output_path(path,overwrite).open('w',encoding='utf-8',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=fields,extrasaction='raise');writer.writeheader();writer.writerows(rows)

def features(document):
    if not isinstance(document,dict):raise ValueError('GeoJSON must be an object.')
    kind=document.get('type')
    if kind=='FeatureCollection':
        items=document.get('features')
        if not isinstance(items,list) or any(not isinstance(item,dict) or item.get('type')!='Feature' for item in items):raise ValueError('FeatureCollection requires a list of Feature objects.')
        return items
    if kind=='Feature':return [document]
    if kind in {'Point','MultiPoint','LineString','MultiLineString','Polygon','MultiPolygon','GeometryCollection'}:return [{'type':'Feature','properties':{},'geometry':document}]
    raise ValueError('Unsupported GeoJSON object type.')

def collection(items,template=None):
    result={'type':'FeatureCollection','features':items}
    if isinstance(template,dict) and 'crs' in template:
        result['crs']=json.loads(json.dumps(template['crs']))
    return result

def positions(geometry):
    if geometry is None:return
    if geometry.get('type')=='GeometryCollection':
        for item in geometry.get('geometries',[]):yield from positions(item)
        return
    def walk(value):
        if isinstance(value,list) and len(value)>=2 and all(isinstance(v,(int,float)) and not isinstance(v,bool) and math.isfinite(v) for v in value[:2]):yield value
        elif isinstance(value,list):
            for child in value:yield from walk(child)
        else:raise ValueError('Coordinates must contain finite numeric positions.')
    yield from walk(geometry.get('coordinates'))
