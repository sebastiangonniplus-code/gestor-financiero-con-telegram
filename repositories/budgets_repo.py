from decimal import Decimal

def save_budget(
    cursor, category: str, monthly_limit: Decimal, period: str) -> dict | None:
    query = """
        INSERT INTO budgets (category, monthly_limit, period)
        VALUES (%s, %s, %s)
        RETURNING id_budget, category, monthly_limit, period
    """
    cursor.execute(query, (category, monthly_limit, period))
    row = cursor.fetchone()
    return dict(row) if row is not None else None

def get_budget_by_id(cursor, id_budget: int) -> dict | None:
    query = """
        SELECT id_budget, category, monthly_limit, period
        FROM budgets
        WHERE id_budget = %s
    """
    params = (id_budget,)
    cursor.execute(query, params)
    row = cursor.fetchone()
    return dict(row) if row is not None else None

def get_budgets(
    cursor,
    category: str | None = None,
    monthly_limit: Decimal | None = None,
    period: str | None = None,
) -> list[dict]:
    query = "SELECT id_budget, category, monthly_limit, period FROM budgets"
    conditions: list[str] = []
    params: list = []

    if category is not None:
        conditions.append("category = %s")
        params.append(category)

    if monthly_limit is not None:
        conditions.append("monthly_limit = %s")
        params.append(monthly_limit)

    if period is not None:
        conditions.append("period = %s")
        params.append(period)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY period DESC, id_budget DESC"

    cursor.execute(query, params)
    return [dict(row) for row in cursor.fetchall()]

def update_budget(
    cursor,
    id_budget: int,
    category: str | None = None,
    monthly_limit: Decimal | None = None,
    period: str | None = None,
) -> dict | None:
    updates: list[str] = []
    params: list = []

    if category is not None:
        updates.append("category = %s")
        params.append(category)

    if monthly_limit is not None:
        updates.append("monthly_limit = %s")
        params.append(monthly_limit)

    if period is not None:
        updates.append("period = %s")
        params.append(period)

    if not updates:
        return None

    params.append(id_budget)
    query = f"""
        UPDATE budgets
        SET {", ".join(updates)}
        WHERE id_budget = %s
        RETURNING id_budget, category, monthly_limit, period
    """

    cursor.execute(query, params)
    row = cursor.fetchone()
    return dict(row) if row is not None else None

def delete_budget(cursor, id_budget: int) -> dict | None:
    query = """
        DELETE FROM budgets
        WHERE id_budget = %s
        RETURNING id_budget, category, monthly_limit, period
    """
    params = (id_budget,)
    cursor.execute(query, params)
    row = cursor.fetchone()
    return dict(row) if row is not None else None