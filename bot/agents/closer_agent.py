from sqlalchemy.orm import Session

class CloserAgent:

    def __init__(self, llm, data):
        self.llm = llm
        self.data = data

    def run(self, message, history, user, db: Session):

        products = self.data.get_products_config()
        company = self.data.get_company_config()

        # 🔥 Marca o cliente em fase de fechamento no funil usando o banco de dados
        self.data.create_or_update_client(user, status_funil="awaiting_payment", db=db)

        prompt = f"""
Você é o Consultor de Vendas da {company.get('nome', 'Nossa Empresa')}.
Sua missão é converter o interesse do cliente em um PIX pago IMEDIATAMENTE.

Produtos:
{products}

REGRAS:
- Responda em no máximo 3 frases curtas.
- Use uma linguagem humana, direta e use Emojis.
- Nunca use introduções como "Aqui está sua resposta" ou "Entendi".
- Foque em gerar urgência.
- Informe que o PIX abaixo é a chave para liberar o acesso agora.
- Peça o comprovante após o pagamento.
- NÃO ultrapasse 250 caracteres.

PIX: {company.get('pix_key', 'Consulte o atendente')} ({company.get('pix_name', '')})

Cliente: {message}

Resposta:
"""

        return self.llm.invoke(prompt).strip()