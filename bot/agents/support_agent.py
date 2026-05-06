class SupportAgent:

    def __init__(self, llm, data):
        self.llm = llm
        self.data = data

    def run(self, message, history):

        faq = self.data.get_faq()

        prompt = f"""
Responda de forma simples.

FAQ:
{faq}

Cliente: {message}

Resposta:
"""

        return self.llm.invoke(prompt).strip()[:300]