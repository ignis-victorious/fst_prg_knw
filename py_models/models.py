#
#  Import LIBRARIES
from sqlmodel import Field, SQLModel

# from pydantic import BaseModel

#  Import FILES

#
#


class Item(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str
    price: float
    is_offer: bool = False


# class ItemResponse(BaseModel):
# name: str
# price: float
# is_offer: bool = False


# class Item(ItemResponse):
#     password: str = "Don't show this"


# class Item(BaseModel):
#     name: str
#     price: float
#     is_offer: bool = False
