from datetime import datetime
from decimal import Decimal
from enum import Enum
from pydantic import BaseModel, Field


class Category(str, Enum):
    # Modela los tipos de categoría que puede haber en el sistema.

    ahorro = "Ahorro"
    gastos_personales = "Gastos personales"
    ocio = "Ocio"


class TypeOfMovement(str, Enum):
    # Modela los tipos de movimiento que puede haber en el sistema.

    ingreso = "ingreso"
    egreso = "egreso"


class CreateTransaction(BaseModel):
    # Modela un movimiento de entrada.

    type_of_movement: TypeOfMovement
    amount: Decimal = Field(..., gt=0)
    category: Category
    description: str | None = None
    datetime: datetime = Field(default_factory=datetime.today)


class OutboundTransaction(BaseModel):
    # Modela cómo se guarda y devuelve una transacción.

    id_transaction: int
    type_of_movement: TypeOfMovement
    amount: Decimal
    category: Category
    description: str | None = None
    datetime: datetime


class Budgets(BaseModel):
    # Modela el presupuesto establecido.

    category: Category
    monthly_limit: Decimal = Field(..., gt=0)
    period: str = Field(..., pattern=r"^\d{4}-(0[1-9]|1[0-2])$")


class OutboundBudgets(BaseModel):
    # Modela cómo se guarda y devuelve el presupuesto.

    id_budget: int
    category: Category
    monthly_limit: Decimal
    period: str