from langchain_community.document_loaders import PyPDFLoader
import json
import re
import os


BASE_PATH = "/app/data"


def clean_text(text):
    text = text.replace("\n", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# 🔥 EXTRAÇÃO DE PRODUTOS MELHORADA
def extract_products(text):
    produtos = []

    blocos = re.split(r"(Plano\s+\w+)", text)

    for i in range(1, len(blocos), 2):
        nome = blocos[i].strip()
        conteudo = blocos[i + 1]

        preco_match = re.search(r"R\$\s?\d+(?:[.,]\d+)?", conteudo)
        preco = preco_match.group() if preco_match else "sob consulta"

        beneficios = re.findall(r"-\s([^\-\.]+)", conteudo)

        produtos.append({
            "nome": nome,
            "preco": preco,
            "descricao": conteudo[:200],
            "beneficios": beneficios[:5],
            "ativo": True
        })

    return produtos


# 🔥 FAQ MELHORADO
def extract_faq(text):
    faq = []

    perguntas = re.findall(r"([A-Z][^?]{10,100}\?)", text)

    for p in perguntas[:10]:
        faq.append({
            "pergunta": p.strip(),
            "resposta": "Me chama que te explico rapidinho 😉"
        })

    return faq


# 🔥 COMPANY FIXO (PODE EDITAR DEPOIS)
def generate_company():
    return {
        "nome": "NEX Corp",
        "descricao": "Automação inteligente de atendimento e vendas via WhatsApp",
        "diferenciais": [
            "Atendimento automático 24h",
            "IA que vende por você",
            "Integração com seu negócio",
            "Aumento real de conversão"
        ],
        "tom": "persuasivo, direto e humano",
        "pix": "21999999999"
    }


# 🔥 CLIENTES INICIAL
def generate_clients():
    return {
        "clientes": []
    }


def save_json(filename, data):
    path = os.path.join(BASE_PATH, filename)

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def run():

    loader = PyPDFLoader('/app/rag/data/base.pdf')
    docs = loader.load()

    full_text = " ".join([clean_text(d.page_content) for d in docs])

    # 📦 PRODUTOS
    produtos = extract_products(full_text)
    save_json("products.json", {"produtos": produtos})

    # 📦 FAQ
    faq = extract_faq(full_text)
    save_json("faq.json", {"faq": faq})

    # 🏢 COMPANY
    company = generate_company()
    save_json("company.json", company)

    # 👥 CLIENTES (base vazia)
    if not os.path.exists("/app/data/clients.json"):
        save_json("clients.json", generate_clients())

    print("✅ JSONs gerados com sucesso!")


if __name__ == "__main__":
    run()