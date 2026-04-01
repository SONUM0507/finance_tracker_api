from models import Transaction, User

def create_user(db, user):
    u = User(**user.dict())
    db.add(u)
    db.commit()
    db.refresh(u)
    return u

def create_transaction(db, txn, user_id):
    t = Transaction(**txn.dict(), user_id=user_id)
    db.add(t)
    db.commit()
    db.refresh(t)
    return t

def get_transactions(db, category=None, txn_type=None):
    q = db.query(Transaction)
    if category:
        q = q.filter(Transaction.category == category)
    if txn_type:
        q = q.filter(Transaction.type == txn_type)
    return q.all()

def update_transaction(db, txn_id, data):
    txn = db.query(Transaction).filter(Transaction.id == txn_id).first()
    if not txn:
        return None
    for key, value in data.dict(exclude_unset=True).items():
        setattr(txn, key, value)
    db.commit()
    return txn

def delete_transaction(db, txn_id):
    txn = db.query(Transaction).filter(Transaction.id == txn_id).first()
    if txn:
        db.delete(txn)
        db.commit()
    return txn
