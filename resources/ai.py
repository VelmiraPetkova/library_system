from flask import request
from flask_restful import Resource

from managers.auth import auth
from managers.chat_history import ChatHistoryManager
from schemas.request.ai import AIChatSchema
from services.llm_service import llm_service

LIBRARY_SYSTEM_PROMPT = """You are a helpful library assistant. 
You help readers find books, suggest reading lists, and answer questions about the library.
Keep answers concise and relevant to books and reading."""


class AIChatResource(Resource):
    @auth.login_required
    def post(self):
        current_user = auth.current_user()
        data = request.get_json()

        schema = AIChatSchema()
        errors = schema.validate(data)
        if errors:
            return {"message": errors}, 400

        try:
            response = llm_service.chat(
                user_message=data["query"],
                system_prompt=LIBRARY_SYSTEM_PROMPT,
            )


            ChatHistoryManager.save(
                user_id=current_user.id,
                query=data["query"],
                response=response,
            )

            return {"response": response}, 200
        except Exception as e:
            return {"message": str(e)}, 503

    @auth.login_required
    def get(self):
        current_user = auth.current_user()
        history = ChatHistoryManager.get_by_user(current_user.id)

        return [
            {
                "id": entry.id,
                "query": entry.query,
                "response": entry.response,
                "created_on": str(entry.created_on),
            }
            for entry in history
        ], 200

    @auth.login_required
    def delete(self):
        current_user = auth.current_user()
        ChatHistoryManager.delete_by_user(current_user.id)
        return {"message": "Chat history cleared."}, 200