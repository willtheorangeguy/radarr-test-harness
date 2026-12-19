from client import *
import sqlite3

db = sqlite3.connect('/config/'+APP+('3' if APP=='whisparr' else '')+'.db')
def add(table, **row):
    sql = f"INSERT INTO {table} ({','.join(row)}) VALUES ({','.join('?' for _ in row)})"
    return db.execute(sql,list(row.values())).lastrowid

profile = int((exchange/'profile').read_text())
title = 'Quartz Meadow'
folder = '/data/library/'+title
now = '2024-01-01 00:00:00'
for i,name in enumerate((title,'Amber Valley')):
    if not db.execute('SELECT 1 FROM MovieMetadata WHERE TmdbId=?',(990001+i,)).fetchone():
        mid=add('MovieMetadata',TmdbId=990001+i,Images='[]',Genres='[]',Title=name,
                SortTitle=name.lower(),CleanTitle=name.lower().replace(' ',''),OriginalTitle=name,
                OriginalLanguage=1,Status=3,Runtime=1,Year=2024,Ratings='{}',Recommendations='[]')
        add('Movies',Path='/data/library/'+name,Monitored=1,QualityProfileId=profile,Added=now,
            Tags='[]',MovieMetadataId=mid,MinimumAvailability=0,MovieFileId=0)
db.commit()
