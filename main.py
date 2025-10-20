#
#  Import LIBRARIES
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlmodel import Session, SQLModel, create_engine, select

#  Import FILES
from py_models.models import Item

# , ItemResponse

#


sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(url=sqlite_url, echo=True)


def create_db_and_tables() -> None:
    SQLModel.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    create_db_and_tables()
    yield
    # shutdown


app: FastAPI = FastAPI(lifespan=lifespan)


@app.post(path="/items/")
def create_item(item: Item) -> Item:
    with Session(bind=engine) as session:
        session.add(instance=item)
        session.commit()
        session.refresh(instance=item)
        return item


@app.get(path="/items/", response_model=list[Item])
def read_items():
    with Session(bind=engine) as session:
        items = session.exec(select(Item)).all()
        return items


#
#  Import LIBRARIES
#  Import FILES
#
#

# if __name__ == "__main__":
#     main()
