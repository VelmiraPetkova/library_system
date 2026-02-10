from flask import request
from flask_restful import Resource

from managers.auth import AuthManager, auth
from managers.user import UserManager
from models import UserRoleEnum
from schemas.request.auth import UserRegisterSchema, UserSignInSchema
from utils.decorator import validate_schema, permission_required


class UserRegistryResource(Resource):
    @validate_schema(UserRegisterSchema)
    def post(self):
        data = request.get_json()

        try:
            user = UserManager.register(data)
            token = AuthManager.encode_token(user)
            return {
                "token": token,
                "message": "User registered successfully",
                "user_id": user.id
            }, 201
        except ValueError as e:
            return {"message": str(e)}, 400


class UserSignInResource(Resource):
    @validate_schema(UserSignInSchema)
    def post(self):
        data = request.get_json()

        try:
            user = UserManager.login(data)
            token = AuthManager.encode_token(user)
            return {
                "message": "Login successful",
                "token": token,
                "user_id": user.id,
                "role": user.role.value
            }, 200
        except ValueError as e:
            return {"message": str(e)}, 401

    @auth.login_required
    @permission_required(UserRoleEnum.AUTHOR)
    def get(self):
        current_user = auth.current_user()

        return {
            "message": "User profile retrieved successfully",
            "user_id": current_user.id,
            "user_name": current_user.user_name,
        }, 200