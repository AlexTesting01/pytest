from db import session

import pytest.tables as tables

result = session.query(
    tables.Films.film_id, tables.Films.title).filter(
        tables.Films.film_id < 150, tables.Films).all()
    
film_ids = session.query(
    tables.Films.film_id).filter(
        tables.Films.film_id < 150).subquery()
    
titles = session.query(
    tables.Films.title).filter(
        tables.Films.film_id.in_(film_ids)).all()

print (result)

print (titles)