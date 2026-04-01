from models import Transaction

def summary(db, user_id):
    txns = db.query(Transaction).filter(Transaction.user_id == user_id).all()
    income = sum(t.amount for t in txns if t.type == "income")
    expense = sum(t.amount for t in txns if t.type == "expense")
    return {"income": income, "expense": expense, "balance": income-expense}

def category_breakdown(db):
    result = {}
    txns = db.query(Transaction).all()
    for t in txns:
        result[t.category] = result.get(t.category, 0) + t.amount
    return result
