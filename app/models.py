from datetime import datetime
from .extensions import db


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(25), nullable=False)

    library = db.relationship(
        "Library",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )


class Library(db.Model):
    __tablename__ = "libraries"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        unique=True,
        nullable=False
    )

    user = db.relationship(
        "User",
        back_populates="library"
    )

    books = db.relationship(
        "Book",
        back_populates="library",
        cascade="all, delete-orphan",
        lazy=True
    )


class Book(db.Model):
    __tablename__ = "books"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    author = db.Column(db.String(25), nullable=False)

    library_id = db.Column(
        db.Integer,
        db.ForeignKey("libraries.id"),
        nullable=False
    )

    library = db.relationship(
        "Library",
        back_populates="books"
    )

    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=datetime.utcnow
    )
