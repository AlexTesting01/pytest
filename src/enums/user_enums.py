from enum import Enum
from src.baseclasses.pyenam import PyEnum

class Genders(Enum):
    female = "female"
    male = "male"
    
class Statusses(PyEnum):
    inactive = "inactive"
    active = "active"
    banned = "banned"
    
class UserErrors(Enum):
    WRONG_EMAIL = "Wrong email"