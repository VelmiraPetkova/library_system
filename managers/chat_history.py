from db import db
from models.chat_history import ChatHistoryModel


class ChatHistoryManager:

    @staticmethod
    def save(user_id: str, query: str, response: str) -> ChatHistoryModel:
        entry = ChatHistoryModel(
            user_id=user_id,
            query=query,
            response=response,
        )
        db.session.add(entry)
        db.session.commit()
        return entry

    @staticmethod
    def get_by_user(user_id: str) -> list:
        return (
            db.session.execute(
                db.select(ChatHistoryModel)
                .filter(ChatHistoryModel.user_id == user_id)
                .order_by(ChatHistoryModel.created_on.asc())
            ).scalars().all()
        )

    @staticmethod
    def delete_by_user(user_id: str) -> None:
        db.session.execute(
            db.delete(ChatHistoryModel)
            .filter(ChatHistoryModel.user_id == user_id)
        )
        db.session.commit()