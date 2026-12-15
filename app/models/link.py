from uuid import UUID, uuid4 

from sqlalchemy import Column, String, DateTime, func, ForeignKey, Text, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime

from app.core.database import Base


class URL(Base):
    __tablename__ = "urls"

    id: Mapped[UUID] = mapped_column(primary_key=True, nullable=False, default=uuid4)
    user_id: Mapped[UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    original: Mapped[str] = mapped_column(Text, nullable=False)
    click_counter: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default="0")
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now(), onupdate=func.now()) 

    user: Mapped["User"] = relationship("User", back_populates="urls")
    url_analytics: Mapped[list["URLANALYTICS"]] = relationship(
        "URLANALYTICS",
        back_populates="url",
        cascade="all, delete-orphan"
    )


class URLANALYTICS(Base):
    __tablename__ = "url_analytics"

    id: Mapped[UUID] = mapped_column(primary_key=True, nullable=False, default=uuid4)
    url_id: Mapped[UUID] = mapped_column(ForeignKey("urls.id", ondelete="CASCADE"), nullable=False, index=True)
    clicked_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False, server_default=func.now())

    url: Mapped["URL"] = relationship(
        "URL",
        back_populates="url_analytics"
    )
