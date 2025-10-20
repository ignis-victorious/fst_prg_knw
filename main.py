#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
from py_models.models import Item, ItemResponse

#


app: FastAPI = FastAPI()


@app.get(path="/")
def read_root() -> dict[str, str]:
    return {"Hello": "World"}


#  READ PATH + QUERY parameters - Ex: http://127.0.0.1:8000/items/11?q=erre
@app.get(path="/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, int | str | None]:
    # print("Read_item")
    return {"item id": item_id, "query": q}


#  POST PATH + QUERY parameters - Ex with 'get': http://127.0.0.1:8000/items/11?q=erre
@app.post(path="/products/")
def list_products(skip: int = 0, limit: int = 10) -> dict[str, int]:
    # print("list_products")
    return {"skip": skip, "limit": limit}


# #  CREATE an item - {"name": "otto","price": 8,"is_offer": false,"password": "Otto not a password"}
# @app.post(path="/items/", response_model=ItemResponse)
# def create_item(item: Item):
#     return ItemResponse


@app.post(path="/items/", response_model=ItemResponse)
def create_item(item: Item) -> ItemResponse:  # Add the return type hint back for clarity
    # 💡 THE FIX: Instantiate the ItemResponse class and pass it the necessary data
    # The 'item' argument is already an Item object (which is a subclass of ItemResponse)
    # Pydantic/FastAPI is smart enough to create an ItemResponse from an Item instance.
    return ItemResponse(name=item.name, price=item.price, is_offer=item.is_offer)

    # Alternatively, Pydantic often allows you to return the Item object itself,
    # and it will automatically filter out the extra fields like 'password'
    # to match the response_model (ItemResponse). You can try this simpler form:
    # return item


# #  CREATE an item - {"name": "otto","price": 8,"is_offer": false,"password": "Otto not a password"}
# @app.post(path="/items/", response_model=Item)  # response_model=ItemResponse)
# def create_item(item: Item) -> Item:
#     return item


# #  CREATE an item - {"name": "erre","price": 100,"is_offer": false}
# @app.post(path="/items/")
# def create_item(item: Item) -> dict[str, str | Item]:
#     # print("Read_item")
#     return {"message": "item created", "item": item}


#
#  Import LIBRARIES
#  Import FILES
#
#

# if __name__ == "__main__":
#     main()
