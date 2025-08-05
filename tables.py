from sqlalchemy import Boolean, Column, Integer, String

from db import Model

class Films(Model):
    __tablename__ = 'films'

    film_id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    status = Column(String, index=True)
    is_premiere = Column(Boolean)
    
    
    
class ItemType(Model):
    __tablename__ = 'item_type'

    item_id = Column(Integer, primary_key=True)
    item_type = Column(String)
