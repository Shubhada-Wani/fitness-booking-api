from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from . import database, models, schemas, crud, auth


models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()
db = database.SessionLocal()

@app.post("/signup")
def signup(user: schemas.UserCreate):
    existing = db.query(models.User).filter(models.User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    if len(user.password) > 72:
       raise HTTPException(status_code=400, detail="Password too long (max 72 characters)")
    user.password = user.password[:72]
    return crud.create_user(db, user)

@app.post("/login")
def login(user: schemas.UserLogin):
    db_user = crud.authenticate_user(db, user.email, user.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = auth.create_access_token({"sub": db_user.id})
    return {"access_token": token, "token_type": "bearer"}

@app.post("/classes")
def create_class(cls: schemas.FitnessClassCreate, current_user: models.User = Depends(auth.get_current_user)):
    return crud.create_class(db, cls)

@app.get("/classes")
def get_classes():
    return db.query(models.FitnessClass).all()

@app.post("/book")
def book(booking: schemas.BookingCreate, current_user: models.User = Depends(auth.get_current_user)):
    result, error = crud.book_class(db, booking, current_user.id)
    if error:
        raise HTTPException(status_code=400, detail=error)
    return result

@app.get("/bookings")
def get_bookings(current_user: models.User = Depends(auth.get_current_user)):
    return db.query(models.Booking).filter(models.Booking.user_id == current_user.id).all()
