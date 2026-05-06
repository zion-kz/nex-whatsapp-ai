import os
import requests


class Waha:
    def __init__(self):
        self.api_url = os.getenv("WAHA_BASE_URL", "http://waha:3000").rstrip("/")
        self.session_name = os.getenv("WAHA_SESSION_NAME", "default")

    def send_message(self, chat_id, message):
        url = f"{self.api_url}/api/sendText"
        payload = {
            "session": self.session_name,
            "chatId": chat_id,
            "text": message,
        }

        try:
            response = requests.post(url, json=payload, timeout=15)
            response.raise_for_status()
            return True
        except requests.exceptions.RequestException as e:
            print(f"Erro ao enviar mensagem para WAHA: {e}")
            return False

    def get_history_messages(self, chat_id, limit=20):
        url = f"{self.api_url}/api/{self.session_name}/chats/{chat_id}/messages"
        params = {
            "limit": limit,
            "downloadMedia": "false",
        }

        try:
            response = requests.get(url, params=params, timeout=15)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao obter histórico de mensagens do WAHA: {e}")
            return []

    def start_typing(self, chat_id):
        url = f"{self.api_url}/api/startTyping"
        payload = {
            "session": self.session_name,
            "chatId": chat_id,
        }

        try:
            response = requests.post(url, json=payload, timeout=8)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao iniciar digitação no WAHA: {e}")

    def stop_typing(self, chat_id):
        url = f"{self.api_url}/api/stopTyping"
        payload = {
            "session": self.session_name,
            "chatId": chat_id,
        }

        try:
            response = requests.post(url, json=payload, timeout=8)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Erro ao parar digitação no WAHA: {e}")