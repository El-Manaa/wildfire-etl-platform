LOAD spatial;
SELECT lat, lon, tags['name'], tags['admin_level'], tags['place']
FROM ST_ReadOSM('./argentina-261103.osm.pbf')
WHERE kind = 'node'
AND tags['admin_level'] = '4'
AND tags['place'] = 'state'
