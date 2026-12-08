from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPConflict, HTTPNotFound

from . import services
from .schemas import OrderSchema, UserSchema


def _body(request, schema):
    try:
        return schema.load(request.json_body)
    except (ValidationError, ValueError) as exc:
        detail = exc.messages if isinstance(exc, ValidationError) else "Body harus berupa JSON"
        raise HTTPBadRequest(json_body={"error": "Data tidak valid", "details": detail}) from exc


def _call(operation, *args):
    try:
        return operation(*args)
    except services.NotFoundError as exc:
        raise HTTPNotFound(json_body={"error": str(exc)}) from exc
    except services.ConflictError as exc:
        raise HTTPConflict(json_body={"error": str(exc)}) from exc


def users_list(request):
    return UserSchema(many=True).dump(services.list_users(request.dbsession))


def users_create(request):
    data = _body(request, UserSchema())
    return UserSchema().dump(_call(services.create_user, request.dbsession, data))


def users_detail(request):
    user = _call(services.get_user, request.dbsession, int(request.matchdict["id"]))
    return UserSchema().dump(user)


def users_update(request):
    data = _body(request, UserSchema())
    user = _call(services.update_user, request.dbsession, int(request.matchdict["id"]), data)
    return UserSchema().dump(user)


def users_delete(request):
    return _call(services.delete_user, request.dbsession, int(request.matchdict["id"]))


def orders_list(request):
    return OrderSchema(many=True).dump(services.list_orders(request.dbsession))


def orders_create(request):
    data = _body(request, OrderSchema())
    return OrderSchema().dump(_call(services.create_order, request.dbsession, data))


def orders_detail(request):
    order = _call(services.get_order, request.dbsession, int(request.matchdict["id"]))
    return OrderSchema().dump(order)


def orders_update(request):
    data = _body(request, OrderSchema())
    order = _call(services.update_order, request.dbsession, int(request.matchdict["id"]), data)
    return OrderSchema().dump(order)


def orders_delete(request):
    return _call(services.delete_order, request.dbsession, int(request.matchdict["id"]))
