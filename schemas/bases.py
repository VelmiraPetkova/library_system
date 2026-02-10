from marshmallow import Schema, fields, validate, validates, ValidationError
from password_strength import PasswordPolicy

policy = PasswordPolicy.from_names(
    length=8,
    uppercase=1,
    special=1,
)


class BaseUserSchema(Schema):
    email = fields.Email(required=True)
    user_name = fields.String(
        required=True,
        validate=validate.Length(min=2, max=10)
    )


class PasswordValidationMixin:
    password = fields.String(required=True, load_only=True)
    password_error = 'Invalid password!'

    @validates('password')
    def validate_password(self, value):
        errors = policy.test(value)
        if errors:
            raise ValidationError(self.password_error)