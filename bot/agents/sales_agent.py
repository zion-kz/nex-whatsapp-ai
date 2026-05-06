class SalesAgent:

    def __init__(self, llm, data):
        self.llm = llm
        self.data = data

    def run(self, message, history):

        products = self.data.get_products()

        prompt = f"""
Você é um vendedor de WhatsApp. nunca ultrapasse 300 caracteres. Seja breve, direto e foque em gerar desejo pelo produto.

Produtos:
{products}

REGRAS:
- máximo 4 linhas
- gerar desejo
- terminar com pergunta

Cliente: {message}

Resposta:
"""

        return self.llm.invoke(prompt).strip()[:300]