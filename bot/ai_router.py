import os
import logging
from typing import List, Dict, Any, Optional

import requests
from sqlalchemy.orm import Session

from bot.memory import Memory
from bot.data_manager import DataManager
from bot.intelligence import IntelligenceLayer

logger = logging.getLogger(__name__)


class AIRouter:
    def __init__(self, data_manager: DataManager):
        self.data_manager = data_manager
        self.memory = Memory()
        self.intel = IntelligenceLayer()
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434").rstrip("/")
        self.model = os.getenv("OLLAMA_MODEL", "llama3.2:3b")

    def handle(self, chat_id: str, message: str, message_id: str, db: Session) -> str:
        logger.info(f"Recebendo mensagem de {chat_id}: {message}")

        if self.data_manager.is_message_processed(message_id, db):
            logger.info(f"Mensagem {message_id} já processada. Ignorando.")
            return ""

        history = self.memory.get(chat_id, db=db)
        analysis = self.data_manager.enrich_message(message)
        intent = analysis["intent"]

        self.data_manager.create_or_update_client(
            chat_id=chat_id,
            db=db,
            status_funil=analysis["status_funil"],
            metadata={
                "last_intent": intent,
                "last_emotion": analysis["emotion"],
            },
        )

        response = self._generate_response(
            chat_id=chat_id,
            message=message,
            history=history,
            intent=intent,
        )

        self.data_manager.log_message(
            chat_id=chat_id,
            message_id=message_id,
            user_msg=message,
            bot_msg=response,
            intent=intent,
            db=db,
        )
        self.memory.save(chat_id, message, response, db=db)

        return response

    def _generate_response(
        self,
        chat_id: str,
        message: str,
        history: List[Dict[str, Any]],
        intent: str,
    ) -> str:
        company = self.data_manager.get_company_config()
        products = self.data_manager.get_products_config().get("produtos", [])
        faq = self.data_manager.get_faq().get("faq", [])

        fallback = self._fallback_response(message=message, intent=intent, products=products, company=company)

        prompt = self._build_prompt(
            company=company,
            products=products,
            faq=faq,
            history=history,
            message=message,
            intent=intent,
            fallback_hint=fallback,
        )

        llm_text = self._call_ollama(prompt)
        if llm_text:
            cleaned = llm_text.strip()
            if cleaned:
                return cleaned

        return fallback

    def _build_prompt(
        self,
        company: Dict[str, Any],
        products: List[Dict[str, Any]],
        faq: List[Dict[str, Any]],
        history: List[Dict[str, Any]],
        message: str,
        intent: str,
        fallback_hint: str,
    ) -> str:
        company_name = company.get("nome", "NEX Corp")
        tone = company.get("tom_de_voz", "consultivo, ágil e persuasivo")

        product_lines = []
        for product in products[:5]:
            nome = product.get("nome", "Plano")
            preco = product.get("preco", "sob consulta")
            desc = product.get("descricao", "")
            product_lines.append(f"- {nome} | {preco} | {desc}")

        faq_lines = []
        for item in faq[:5]:
            q = item.get("pergunta", "")
            a = item.get("resposta", "")
            faq_lines.append(f"- Q: {q}\n  A: {a}")

        history_text = "\n".join([f"{item['role']}: {item['content']}" for item in history[-8:]])

        return f"""
Você é o atendente de WhatsApp da empresa {company_name}.
Tom de voz: {tone}.
Objetivo: responder de forma humana, curta, clara e persuasiva.
Idioma: português do Brasil.

Regras:
- Não invente preços.
- Não fale que é IA.
- Se a mensagem for sobre preço, mostre os planos de forma objetiva.
- Se a intenção for compra, conduza para fechamento.
- Se for suporte, oriente com calma.
- Se não souber algo com segurança, peça uma informação curta para continuar.
- Não escreva em formato de lista longa.
- Não use emojis demais.

Contexto da empresa:
{company.get("proposta_valor", "")}

Diferenciais:
{", ".join(company.get("diferenciais", []))}

Produtos disponíveis:
{chr(10).join(product_lines) if product_lines else "Nenhum produto cadastrado ainda."}

FAQ:
{chr(10).join(faq_lines) if faq_lines else "Sem FAQ carregado."}

Histórico recente:
{history_text if history_text else "Sem histórico ainda."}

Intenção detectada:
{intent}

Mensagem do cliente:
{message}

Resposta desejada:
{fallback_hint}
""".strip()

    def _call_ollama(self, prompt: str) -> Optional[str]:
        url = f"{self.ollama_base_url}/api/generate"
        payload = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.4,
                    "num_predict": 100
            },
        }

        try:
            response = requests.post(url, json=payload, timeout=200)
            response.raise_for_status()
            data = response.json()
            return data.get("response")
        except Exception as e:
            logger.warning(f"Ollama indisponível ou falhou: {e}")
            return None

    def _fallback_response(
        self,
        message: str,
        intent: str,
        products: List[Dict[str, Any]],
        company: Dict[str, Any],
    ) -> str:
        nome_empresa = company.get("nome", "NEX Corp")
        primeiro_produto = products[0] if products else {}
        nome_plano = primeiro_produto.get("nome", "um dos planos")
        preco_plano = primeiro_produto.get("preco", "sob consulta")

        if intent == "greeting":
            return f"Oi! Eu sou da {nome_empresa}. Me diz rapidinho o que você precisa que eu já te direciono."
        if intent == "support":
            return "Claro. Me fala exatamente o ponto que eu te explico sem enrolação."
        if intent == "closer":
            return "Perfeito. Me passa seu nome e o melhor horário, que eu já encaminho o próximo passo."
        if intent == "sales":
            return f"Temos opções como {nome_plano} a partir de {preco_plano}. Me diz o que você quer automatizar que eu te mostro o melhor caminho."
        return f"Entendi. Me explica um pouco mais do que você quer fazer com a {nome_empresa}, que eu sigo daqui."