from sqlalchemy import String, Date
from sqlalchemy.orm import mapped_column, DeclarativeBase, Mapped

from database import engine


class Base(DeclarativeBase):
    pass


class Applicant(Base):
    __tablename__ = "applicants"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    first_name: Mapped[str] = mapped_column(
        String(100)
    )

    last_name: Mapped[str] = mapped_column(
        String(100)
    )

    email: Mapped[str] = mapped_column(
        String(100)
    )

    date: Mapped[str] = mapped_column(
        Date
    )

    occupation: Mapped[str] = mapped_column(
        String(100)
    )


Base.metadata.create_all(engine)
