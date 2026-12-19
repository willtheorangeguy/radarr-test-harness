from client import *
d=json.loads(manifest.read_text())
movie,=[m for m in api('movie') if m['id']==d['second'] and m['monitored'] and not m['hasFile']]
tag=next((t for t in api('tag') if t['label']=='missing'),None) or api('tag',{'label':'missing'})
movie['tags']=sorted(set(movie['tags']+[tag['id']]))
api('movie/'+str(movie['id']),movie,'PUT')
