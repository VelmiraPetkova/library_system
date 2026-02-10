from functools import wraps

from flask import request
from flask_restful import abort
from marshmallow import ValidationError

from managers.auth import auth


def permission_required(required_role):
    def decorator(function):
        @wraps(function)
        def decorator_function(*args, **kwargs):
            current_user = auth.current_user()
            if current_user.role != required_role:
                abort(403)
            return function(*args, **kwargs)
        return decorator_function
    return decorator


def validate_schema(schema):
    def decorator(function):
        @wraps(function)
        def decorator_function(*args, **kwargs):
            schema_obj = schema()
            data = request.get_json()
            errors = schema_obj.validate(data)
            if errors:
                raise ValidationError(errors)
            return function(*args, **kwargs)
        return decorator_function
    return decorator