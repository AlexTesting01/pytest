from pydantic import BaseModel, field_validator, Field

class Post(BaseModel):
    id: int = Field(le=3)
    title: str
    
    # @field_validator("id")
    # def check_that_id_is_less_two(cls,v):
    #     if v > 3:
    #         raise ValueError("Id is not less than two")
    #     else:
    #         return v

