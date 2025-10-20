#
#  Import LIBRARIES
from pydantic import BaseModel  #  Import FILES

#
#


class ItemResponse(BaseModel):
    name: str
    price: float
    is_offer: bool = False


class Item(ItemResponse):
    password: str = "Don't show this"


# class Item(BaseModel):
#     name: str
#     price: float
#     is_offer: bool = False
