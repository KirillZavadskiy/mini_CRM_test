from sqlalchemy import (Boolean, Column, DateTime, ForeignKey, Integer, String,
                        Table, Text)
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, relationship
from sqlalchemy.sql import func


class Base(AsyncAttrs, DeclarativeBase):

    __abstract__ = True
    id = Column(Integer, primary_key=True)


operator_mtm_source = Table(
    'OperatorSource',
    Base.metadata,
    Column(
        'username_id',
        ForeignKey('username.id', ondelete="CASCADE"),
        primary_key=True
    ),
    Column(
        'title_id',
        ForeignKey('title.id', ondelete="CASCADE"),
        primary_key=True
    ),
)


class Operator(Base):

    __tablename__ = "operators"
    username = Column(String, unique=True)
    password_hash = Column(String)
    is_active = Column(Boolean, default=False)
    limit = Column(Integer)
    source = relationship(
        "Source",
        secondary="OperatorSource",
        back_populates="operator_source",
        lazy="selectin"
    )


class Source(Base):

    __tablename__ = "sources"
    title = Column(String, unique=True)
    weight = Column(Integer)
    messages = relationship("Message", back_populates="source_message")
    operator_source = relationship(
        "Operator",
        secondary="OperatorSource",
        back_populates="source",
        lazy="selectin"
    )


class Message(Base):

    __tablename__ = "messages"
    description = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    client_id = Column(Integer, ForeignKey('clients.id'), nullable=False)
    client_message = relationship(
        "Client",
        back_populates="messages",
        lazy="selectin"
    )

    source_id = Column(Integer, ForeignKey('sources.id'), nullable=False)
    source_message = relationship(
        "Source",
        back_populates="messages",
        lazy="selectin"
    )


class Client(Base):

    __tablename__ = "clients"
    name = Column(String)
    email = Column(String, unique=True, nullable=False)
    messages = relationship(
        "Message",
        back_populates="client_message",
        lazy="selectin"
    )
