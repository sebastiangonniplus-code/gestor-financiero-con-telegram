from schemes import TypeOfMovement
from datetime import datetime as tx_datetime
from decimal import Decimal

def save_transaction(cursor, type_of_movement: TypeOfMovement, amount: Decimal, category: str, description: str, datetime: tx_datetime) -> dict | None:
    consultation = """
        INSERT INTO transactions (type_of_movement, amount, category, description, datetime)
        VALUES (%s, %s, %s, %s, %s)
        RETURNING id_transaction, type_of_movement, amount, category, description, datetime;
    """
    cursor.execute(consultation, ( type_of_movement.value, amount, category, description, datetime))
    return cursor.fetchone()    


def get_transaction_by_id(cursor, id_transaction: int) -> dict | None:
    consultation = """
        SELECT id_transaction, type_of_movement, amount, category, description, datetime FROM transactions
        WHERE id_transaction = %s
    """
    params = (id_transaction,)
    cursor.execute(consultation,params)
    return cursor.fetchone()

def get_transactions(cursor, type_of_movement: TypeOfMovement| None= None, amount: Decimal | None= None, category: str |None= None, description: str | None= None, start_datetime: tx_datetime | None= None, end_datetime: tx_datetime | None= None) -> list[dict]:
    query = "SELECT id_transaction, type_of_movement, amount, category, description, datetime FROM transactions"
    conditions: list[str] = []
    params: list = []

    if type_of_movement is not None:
        conditions.append("type_of_movement = %s")
        params.append(type_of_movement.value)

    if amount is not None:
        conditions.append("amount = %s")
        params.append(amount)

    if category is not None:
        conditions.append("category = %s")
        params.append(category)

    if description is not None:
        conditions.append("description = %s")
        params.append(description)

    if start_datetime is not None:
        conditions.append("datetime >= %s")
        params.append(start_datetime)

    if end_datetime is not None:
        conditions.append("datetime <= %s")
        params.append(end_datetime)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY datetime DESC, id_transaction DESC"

    cursor.execute(query, params)
    return cursor.fetchall()

def update_transaction(cursor, id_transaction: int, type_of_movement: TypeOfMovement| None= None, amount: Decimal|None= None, category: str|None= None, description: str| None= None) -> dict | None:
    consultation = """
        UPDATE transactions
        SET type_of_movement = %s, amount= %s, category= %s, description= %s
        WHERE id_transaction = %s
        RETURNING id_transaction, type_of_movement, amount, category, description, datetime
    """
    movement_value = type_of_movement.value if type_of_movement is not None else None
    params = (movement_value, amount, category, description, id_transaction,)
    cursor.execute(consultation,params)
    return cursor.fetchone()

def delete_transaction(cursor, id_transaction: int) -> dict| None:
    consultation = """ 
        DELETE FROM transactions
        WHERE id_transaction = %s
        RETURNING id_transaction, type_of_movement, amount, category, description, datetime

    """
    params = (id_transaction,)
    cursor.execute(consultation, params)
    return cursor.fetchone()