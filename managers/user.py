from werkzeug.security import generate_password_hash, check_password_hash

from db import db
from models import UserModel


class UserManager:

    @staticmethod
    def register(user_data):
        if UserModel.query.filter_by(email=user_data['email']).first():
            raise ValueError("Email already registered")

        user_data['password'] = generate_password_hash(
            user_data['password'],
            method='pbkdf2:sha256'
        )

        user = UserModel(**user_data)
        db.session.add(user)
        db.session.flush()

        return user

    @staticmethod
    def login(user_data):
        user = UserModel.query.filter_by(email=user_data['email']).first()

        if not user or not check_password_hash(user.password, user_data['password']):
            raise ValueError("Invalid credentials")

        return user

    @staticmethod
    def get_user_by_id(user_id):
        return UserModel.query.filter_by(id=user_id).first()