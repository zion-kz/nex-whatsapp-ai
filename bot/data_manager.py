from datetime import datetime
from typing import Optional, List, Dict, Any

from sqlalchemy.orm import Session

from database import Client, MessageLog, ConversationHistory
from bot.data_loader import DataLoader
from bot.intelligence import IntelligenceLayer


class DataManager:
    def __init__(self):
        self.loader = DataLoader()

    def get_company_config(self) -> Dict[str, Any]:
        return self.loader.get_company() or {}

    def get_products_config(self) -> Dict[str, Any]:
        return self.loader.get_products() or {}

    def get_faq(self) -> Dict[str, Any]:
        return self.loader.get_faq() or {}

    def create_or_update_client(
        self,
        chat_id: str,
        db: Session,
        status_funil: Optional[str] = None,
        metadata: Optional[Dict[str, Any]] = None,
    ) -> Client:
        client = db.query(Client).filter(Client.phone_number == chat_id).first()

        if not client:
            client = Client(
                phone_number=chat_id,
                first_contact_at=datetime.utcnow(),
                last_interaction_at=datetime.utcnow(),
            )
            db.add(client)

        if status_funil is not None:
            client.status_funil = status_funil #type:ignore

        client.last_interaction_at = datetime.utcnow() #type:ignore

        if metadata:
            current_meta = client.metadata_json or {}
            current_meta.update(metadata)
            client.metadata_json = current_meta #type:ignore

        return client

    def is_message_processed(self, message_id: Optional[str], db: Session) -> bool:
        if not message_id:
            return False

        return (
            db.query(MessageLog)
            .filter(MessageLog.message_id == str(message_id))
            .first()
            is not None
        )

    def log_message(
        self,
        chat_id: str,
        message_id: str,
        user_msg: str,
        bot_msg: Optional[str],
        intent: Optional[str],
        db: Session,
    ) -> None:
        log = MessageLog(
            chat_id=chat_id,
            message_id=str(message_id),
            user_message=user_msg,
            bot_response=bot_msg,
            intent=intent,
            processed=True,
        )
        db.add(log)

    def save_conversation(
        self,
        chat_id: str,
        user_msg: str,
        bot_msg: str,
        db: Session,
    ) -> None:
        db.add_all([
            ConversationHistory(chat_id=chat_id, role="user", content=user_msg),
            ConversationHistory(chat_id=chat_id, role="bot", content=bot_msg),
        ])

    def get_conversation_history(
        self,
        chat_id: str,
        limit: int,
        db: Session,
    ) -> List[Dict[str, str]]:
        entries = (
            db.query(ConversationHistory)
            .filter(ConversationHistory.chat_id == chat_id)
            .order_by(ConversationHistory.timestamp.desc())
            .limit(limit)
            .all()
        )

        return [
            {"role": str(entry.role), "content": str(entry.content)}
            for entry in reversed(entries)
        ]

    def enrich_message(self, message: str) -> Dict[str, str]:
        try:
            intel = IntelligenceLayer()
            intent = intel.detect_intent(message)
            emotion = intel.detect_emotion(message)
            funil = intel.detect_funil(intent)

            return {
                "intent": intent,
                "emotion": emotion,
                "status_funil": funil,
            }
        except Exception:
            return {
                "intent": "unknown",
                "emotion": "neutral",
                "status_funil": "topo",
            }