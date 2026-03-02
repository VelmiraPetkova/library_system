import uuid
from sqlalchemy.sql import func
from db import db


class ChatHistoryModel(db.Model):
    __tablename__ = "chat_history"

    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    query = db.Column(db.Text, nullable=False)
    response = db.Column(db.Text, nullable=False)
    created_on = db.Column(db.DateTime, server_default=func.now())

    user_id = db.Column(db.String, db.ForeignKey("users.id"), nullable=False)
    user = db.relationship("UserModel", backref="chat_history")