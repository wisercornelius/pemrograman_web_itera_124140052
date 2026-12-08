from sqlalchemy import select
from sqlalchemy.orm import Session, selectinload

from .models import Order, User


class NotFoundError(Exception):
    pass


class ConflictError(Exception):
    pass


def list_users(session: Session):
    return session.scalars(select(User).options(selectinload(User.orders)).order_by(User.id)).all()


def get_user(session: Session, user_id: int):
    user = session.scalar(
        select(User).options(selectinload(User.orders)).where(User.id == user_id)
    )
    if user is None:
        raise NotFoundError("User tidak ditemukan")
    return user


def create_user(session: Session, data: dict):
    if session.scalar(select(User.id).where(User.email == data["email"])):
        raise ConflictError("Email sudah digunakan")
    user = User(**data)
    session.add(user)
    session.flush()
    return user


def update_user(session: Session, user_id: int, data: dict):
    user = get_user(session, user_id)
    duplicate = session.scalar(select(User.id).where(User.email == data["email"], User.id != user_id))
    if duplicate:
        raise ConflictError("Email sudah digunakan")
    user.name, user.email = data["name"], data["email"]
    session.flush()
    return user


def delete_user(session: Session, user_id: int):
    user = get_user(session, user_id)
    session.delete(user)
    return {"message": "User berhasil dihapus"}


def list_orders(session: Session):
    return session.scalars(select(Order).options(selectinload(Order.user)).order_by(Order.id)).all()


def get_order(session: Session, order_id: int):
    order = session.scalar(
        select(Order).options(selectinload(Order.user)).where(Order.id == order_id)
    )
    if order is None:
        raise NotFoundError("Order tidak ditemukan")
    return order


def create_order(session: Session, data: dict):
    user = session.get(User, data["user_id"])
    if user is None:
        raise NotFoundError("User untuk order tidak ditemukan")
    order = Order(**data)
    session.add(order)
    session.flush()
    return get_order(session, order.id)


def update_order(session: Session, order_id: int, data: dict):
    order = get_order(session, order_id)
    if session.get(User, data["user_id"]) is None:
        raise NotFoundError("User untuk order tidak ditemukan")
    order.user_id = data["user_id"]
    order.item, order.quantity, order.total = data["item"], data["quantity"], data["total"]
    session.flush()
    return get_order(session, order_id)


def delete_order(session: Session, order_id: int):
    order = get_order(session, order_id)
    session.delete(order)
    return {"message": "Order berhasil dihapus"}
