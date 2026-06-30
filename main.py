from fastapi import FastAPI, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import random
import string


from database import SessionLocal, engine
from models import Base, URL



Base.metadata.create_all(
    bind=engine
)



app = FastAPI()



def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()



def generate_code():

    chars = string.ascii_letters + string.digits

    return ''.join(
        random.choice(chars)
        for _ in range(6)
    )



@app.post("/shorten")
def shorten(
    url:str,
    db:Session=Depends(get_db)
):

    code = generate_code()


    new_url = URL(
        original_url=url,
        short_code=code
    )


    db.add(new_url)

    db.commit()


    return {
        "short_url":
        f"http://localhost:8000/{code}"
    }




@app.get("/{code}")
def redirect(
    code:str,
    db:Session=Depends(get_db)
):

    result = (
        db.query(URL)
        .filter(
            URL.short_code == code
        )
        .first()
    )


    if result:

        return RedirectResponse(
            result.original_url
        )


    return {
        "error":
        "URL not found"
    }