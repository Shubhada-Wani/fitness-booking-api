from sqlalchemy.orm import Session
from . import models, schemas, auth
from datetime import datetime

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = auth.get_password_hash(user.password)
    db_user = models.User(name=user.name, email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def authenticate_user(db: Session, email: str, password: str):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user or not auth.verify_password(password, user.hashed_password):
        return None
    return user

def create_class(db: Session, cls: schemas.FitnessClassCreate):
    db_cls = models.FitnessClass(**cls.dict())
    db.add(db_cls)
    db.commit()
    db.refresh(db_cls)
    return db_cls

def book_class(db: Session, booking: schemas.BookingCreate, user_id: int):
    cls = db.query(models.FitnessClass).filter(models.FitnessClass.id == booking.class_id).first()
    if not cls:
        return None, "Class not found"
    if cls.availableSlots <= 0:
        return None, "No slots available"
    cls.availableSlots -= 1
    db_booking = models.Booking(**booking.dict(), user_id=user_id)
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking, None
