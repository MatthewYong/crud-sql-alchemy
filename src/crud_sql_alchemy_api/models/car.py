from sqlalchemy import String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from crud_sql_alchemy_api.db.base import Base

class Car(Base):
    __tablename__ = "cars"
    __table_args__ = (
        UniqueConstraint("make", "model", "year", name="uq_cars_make_model_year"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    make: Mapped[str] = mapped_column(String(50))
    model: Mapped[str] = mapped_column(String(50))
    year: Mapped[int]
    color: Mapped[str] = mapped_column(String(30))
    price: Mapped[float]
