from typing import Any, Dict, List

from sqlalchemy.orm import Session

from bot.data_manager import DataManager


class Memory:
    def __init__(self):
        self.data_manager = DataManager()

    def get(self, chat_id: str, db: Session, limit: int = 10) -> List[Dict[str, Any]]:
        return self.data_manager.get_conversation_history(
            chat_id=chat_id,
            limit=limit,
            db=db,
        )

    def save(self, chat_id: str, user_message: str, bot_response: str, db: Session):
        self.data_manager.save_conversation(
            chat_id=chat_id,
            user_msg=user_message,
            bot_msg=bot_response,
            db=db,
        )