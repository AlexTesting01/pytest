from typing import List
from pydantic import BaseModel, Field, HttpUrl, UUID4, PaymentCardNumber, EmailStr
from src.enums.user_enums import Statusses
from pydantic.types import PastDate, FutureDate
from pydantic.networks import IPv6Address, IPv4Address
from pydantic.color import Color

from exa

class Phisical(BaseModel):
  color: Color
  photo: HttpUrl
  uuid: UUID4
  

class Owners(BaseModel):
    name: str
    card_number: PaymentCardNumber
    email: EmailStr
    
    
    
class DetailedInfo(BaseModel):
    phisical: Phisical
    owners: List[Owners]

class Computer(BaseModel):
    status: Statusses
    activated_at: PastDate
    expiration_at: FutureDate
    host_v4: IPv4Address
    host_v6: IPv6Address
    deteiled_info:
    
    