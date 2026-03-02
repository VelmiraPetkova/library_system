from marshmallow import Schema, fields, validate


class AIChatSchema(Schema):
    query = fields.String(required=True, validate=validate.Length(min=3, max=500))