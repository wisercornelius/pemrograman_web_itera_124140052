from marshmallow import Schema, fields, validate


class OrderSummarySchema(Schema):
    id = fields.Int(dump_only=True)
    item = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    quantity = fields.Int(required=True, validate=validate.Range(min=1))
    total = fields.Decimal(required=True, as_string=True, places=2, validate=validate.Range(min=0))


class UserSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=120))
    email = fields.Email(required=True)
    orders = fields.List(fields.Nested(OrderSummarySchema), dump_only=True)


class OrderSchema(Schema):
    id = fields.Int(dump_only=True)
    user_id = fields.Int(required=True, validate=validate.Range(min=1))
    item = fields.Str(required=True, validate=validate.Length(min=1, max=200))
    quantity = fields.Int(required=True, validate=validate.Range(min=1))
    total = fields.Decimal(required=True, as_string=True, places=2, validate=validate.Range(min=0))
    user = fields.Nested(UserSchema(only=("id", "name", "email")), dump_only=True)
