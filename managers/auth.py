from datetime import timedelta, datetime

import jwt
from decouple import config
from flask_httpauth import HTTPTokenAuth

from models import UserModel

auth = HTTPTokenAuth(scheme='Bearer')


class AuthManager:

    @staticmethod
    def encode_token(user):
        payload = {
            'exp': datetime.utcnow() + timedelta(days=2),
            'sub': user.id
        }
        return jwt.encode(
            payload,
            key=config('SECRET_KEY'),
            algorithm="HS256"
        )

    @staticmethod
    def decode_token(token):
        try:
            result = jwt.decode(
                jwt=token,
                key=config('SECRET_KEY'),
                algorithms=["HS256"]
            )
            return result['sub']
        except jwt.exceptions.InvalidTokenError:
            raise Exception("Please login again")


@auth.verify_token
def verify_token(token):
    try:
        user_id = AuthManager.decode_token(token)
        return UserModel.query.filter_by(id=user_id).first()
    except Exception:
        return None