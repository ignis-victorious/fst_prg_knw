#
#  Import LIBRARIES
from fastapi import FastAPI

#  Import FILES
#


app: FastAPI = FastAPI()


@app.get(path="/")
def read_root() -> dict[str, str]:
    return {"Hello": "World"}


#  READ PATH parameters - Ex: http://127.0.0.1:8000/items/11
# @app.get(path="/items/{item_id}")
# def read_item(item_id: int) -> dict[str, int]:
#     return {"item id": item_id}


#  READ PATH + QUERY parameters - Ex: http://127.0.0.1:8000/items/11?q=erre
@app.get(path="/items/{item_id}")
def read_item(item_id: int, q: str | None = None) -> dict[str, int | str | None]:
    print("Read_item")
    return {"item id": item_id, "query": q}


#  POST PATH + QUERY parameters - Ex: http://127.0.0.1:8000/items/11?q=erre
@app.post(path="/products/")
def list_products(skip: int = 0, limit: int = 10) -> dict[str, int]:
    print("list_products")
    return {"skip": skip, "limit": limit}


# skip: int = 11
# limit: int = 12

#
#  Import LIBRARIES
#  Import FILES
#
#
# def main():
#     print("Hello from fst-prg-knw!")read_item(item_id=55, q="Erre")
# print("Read_item")
# list_products(skip=11, limit=18)
# print("list_products")

# skip: int = 11
# limit: int = 12
# if __name__ == "__main__":
#     main()
