class IntelligenceLayer:
    def detect_intent(self, message: str) -> str:
        msg = (message or "").lower()

        if any(x in msg for x in ["oi", "olá", "ola", "bom dia", "boa tarde", "boa noite", "e aí", "eai"]):
            return "greeting"

        if any(x in msg for x in ["preço", "valor", "quanto custa", "custo", "plano", "tabela"]):
            return "sales"

        if any(x in msg for x in ["como funciona", "funciona", "dúvida", "duvida", "ajuda", "suporte"]):
            return "support"

        if any(x in msg for x in ["quero", "contratar", "fechar", "comprar", "assinar", "pix", "link"]):
            return "closer"

        return "unknown"

    def detect_emotion(self, message: str) -> str:
        msg = (message or "").lower()

        if any(x in msg for x in ["urgente", "rápido", "rapido", "agora"]):
            return "urgent"

        if any(x in msg for x in ["não confio", "nao confio", "medo", "suspeito"]):
            return "fear"

        if any(x in msg for x in ["ok", "entendi", "beleza", "show"]):
            return "neutral"

        return "neutral"

    def detect_funil(self, intent: str) -> str:
        mapping = {
            "greeting": "topo",
            "support": "topo",
            "sales": "meio",
            "closer": "fundo",
            "unknown": "topo",
        }
        return mapping.get(intent, "topo")