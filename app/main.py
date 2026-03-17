import mysql.connector
from fastapi import FastAPI

#connection to mysql
cnx = mysql.connector.connect(password='root', database='digital_hunter', host='mysql', port=3306)
cursor = cnx.cursor()

#fastapi
app = FastAPI()

@app.get('/moving-targets')
def get_moving_targets():
    cursor.execute("""select priority_level, target_name, entity_id from targets where (priority_level = 1 or priority_level) = 2 and movement_distance_km > 5""")
    cnx.commit()
    items = []
    for i in cursor:
        items.append(i)
    
    return {"results":items}

@app.get('/gather-analysis')
def get_gather_analysis():
    cursor.execute("""select signal_type, count(*) from targets group by signal_type sort by asc""")
    cnx.commit()
    items = []
    for i in cursor:
        items.append(i)
    
    return {"results":items}


@app.get('/unrecognized')
def get_unrecognized():
    cursor.execute("""select entity_id from targets where priority_level=99 sort by desc limit 3""")
    cnx.commit()
    items = []
    for i in cursor:
        items.append(i)
    
    return {"results":items}


@app.get('/sleeper_cell')
def get_gather_analysis():
    cursor.execute("""select entity_id from targets """)
    cnx.commit()
    items = []
    for i in cursor:
        items.append(i)
    
    return {"results":items}