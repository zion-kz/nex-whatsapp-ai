import traceback
import uuid
from flask import Flask, request, jsonify

from bot.ai_router import AIRouter
from bot.data_manager import DataManager
from database import SessionLocal, create_tables
from services.waha import Waha
app = Flask(__name__)

data_manager = DataManager()
bot = AIRouter(data_manager=data_manager)
waha = Waha()

create_tables()


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/chatbot/webhook/", methods=["POST"])
def webhook():
    db = SessionLocal()
    chat_id = None

    try:
        data = request.json or {}
        payload = data.get("payload", {})

        chat_id = payload.get("from")
        message = payload.get("body")
        message_id = str(payload.get("id") or payload.get("messageId") or uuid.uuid4())

        if not chat_id or message is None:
            return jsonify({"status": "invalid payload"}), 400

        if "@g.us" in chat_id or "status@broadcast" in chat_id:
            return jsonify({"status": "ignored source"}), 200

        if data_manager.is_message_processed(message_id, db):
            return jsonify({"status": "duplicate ignored"}), 200

        waha.start_typing(chat_id)

        response = bot.handle(
            chat_id=chat_id,
            message=message,
            message_id=message_id,
            db=db,
        )

        if not response:
            response = "Tô por aqui 👀 pode repetir?"

        db.commit()

        waha.send_message(chat_id, response)
        waha.stop_typing(chat_id)

        return jsonify({"status": "ok"}), 200

    except Exception:
        db.rollback()
        print("--- ERRO NO WEBHOOK ---")
        traceback.print_exc()

        if chat_id:
            try:
                waha.send_message(chat_id, "Deu um pequeno bug aqui 😅 tenta de novo pra mim?")
            except Exception:
                pass

        return jsonify({"status": "error"}), 500

    finally:
        db.close()


if __name__ == "__main__":
    create_tables()
    app.run(host="0.0.0.0", port=5000, debug=False)