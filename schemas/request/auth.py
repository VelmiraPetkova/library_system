from marshmallow import fields, validate, Schema

from models import UserRoleEnum
from schemas.bases import PasswordValidationMixin, BaseUserSchema


class UserRegisterSchema(PasswordValidationMixin, BaseUserSchema):
    role = fields.String(validate=validate.OneOf(
        [role.name for role in UserRoleEnum]
    ))
    password_error = 'Password must contain uppercase, number and special symbol'


class UserSignInSchema(PasswordValidationMixin, Schema):
    email = fields.Email(required=True)
    password_error = 'Not a valid password!'