from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

import models, schemas, crud, services, utils
from database import engine
from dependencies import get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advanced Finance Tracker")

# USER
@app.post("/users/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

# TRANSACTION CREATE
@app.post("/transactions/{user_id}")
def create_txn(user_id: int, txn: schemas.TransactionBase, db: Session = Depends(get_db)):
    return crud.create_transaction(db, txn, user_id)

# TRANSACTION LIST WITH FILTER
@app.get("/transactions/")
def get_txn(category: str = Query(None), txn_type: str = Query(None), db: Session = Depends(get_db)):
    return crud.get_transactions(db, category, txn_type)

# UPDATE
@app.put("/transactions/{txn_id}")
def update_txn(txn_id: int, data: schemas.TransactionUpdate, db: Session = Depends(get_db)):
    txn = crud.update_transaction(db, txn_id, data)
    if not txn:
        raise HTTPException(404, "Not found")
    return txn

# DELETE
@app.delete("/transactions/{txn_id}")
def delete_txn(txn_id: int, db: Session = Depends(get_db)):
    txn = crud.delete_transaction(db, txn_id)
    if not txn:
        raise HTTPException(404, "Not found")
    return {"msg": "deleted"}

# SUMMARY
@app.get("/summary/{user_id}")
def get_summary(user_id: int, db: Session = Depends(get_db)):
    return services.summary(db, user_id)

# CATEGORY BREAKDOWN
@app.get("/analytics/category")
def category(db: Session = Depends(get_db)):
    return services.category_breakdown(db)
