# 🚀 NEX AI Chatbot — Automação Inteligente para WhatsApp

> Um sistema completo de atendimento automatizado com Inteligência Artificial, memória de conversas e integração com WhatsApp em tempo real.

---

## 🧠 Visão Geral

O **NEX AI Chatbot** é uma solução de automação inteligente projetada para transformar conversas em oportunidades de negócio.

Ele atua como um atendente virtual humanizado, capaz de:

* Interpretar intenções do usuário
* Responder com contexto e histórico
* Conduzir vendas
* Oferecer suporte automatizado
* Operar 24/7 sem perda de qualidade

Tudo isso integrado ao WhatsApp, utilizando uma arquitetura moderna baseada em containers.

---

## ⚙️ Arquitetura do Projeto

O sistema é dividido em múltiplos serviços independentes:

```
📦 nex-ai-chatbot
├── 🧠 API (Flask)
│   ├── AIRouter (cérebro da operação)
│   ├── Memory (memória de conversa)
│   ├── Intelligence Layer (interpretação de intenção)
│   └── DataManager (persistência e regras de negócio)
│
├── 🤖 Ollama (LLM local)
│   └── Modelos como Llama 3 / Phi3
│
├── 💬 WAHA (WhatsApp HTTP API)
│   └── Envio e recebimento de mensagens
│
├── 🗄️ PostgreSQL
│   └── Armazenamento de mensagens, clientes e contexto
│
└── 🐳 Docker Compose
    └── Orquestração completa do ambiente
```

---

## 🔄 Fluxo de Funcionamento

```
Usuário (WhatsApp)
        ↓
WAHA (Webhook)
        ↓
API Flask (/chatbot/webhook)
        ↓
AIRouter
   ├── Análise de intenção
   ├── Recuperação de memória
   ├── Construção de prompt
        ↓
Ollama (LLM)
        ↓
Resposta gerada
        ↓
Fallback (se necessário)
        ↓
WAHA envia resposta ao usuário
```

---

## ✨ Funcionalidades

* 💬 Atendimento automático via WhatsApp
* 🧠 Inteligência de contexto e histórico
* 🎯 Classificação de intenção (venda, suporte, etc.)
* 🛒 Condução de funil de vendas
* 🧾 Respostas baseadas em FAQ e produtos
* 🔁 Sistema de fallback inteligente
* 🗂️ Persistência de dados com PostgreSQL
* 🐳 Deploy simplificado com Docker

---

## ⚡ Tecnologias Utilizadas

* **Python + Flask**
* **Ollama (LLM local)**
* **WAHA (WhatsApp API)**
* **PostgreSQL**
* **Docker & Docker Compose**

---

## 🚀 Como Rodar o Projeto

### 1. Clone o repositório

```bash
git clone https://github.com/seu-usuario/nex-ai-chatbot.git
cd nex-ai-chatbot
```

---

### 2. Configure as variáveis de ambiente

Crie um arquivo `.env`:

```env
OLLAMA_BASE_URL=http://ollama:11434
OLLAMA_MODEL=llama3.2:3b
POSTGRES_DB=nex
POSTGRES_USER=nex
POSTGRES_PASSWORD=nex
```

---

### 3. Suba o ambiente

```bash
docker compose up --build
```

---

### 4. Acesse os serviços

* API: http://localhost:5000
* Ollama: http://localhost:11434
* WAHA: http://localhost:3000

---

## 🧪 Testando o Sistema

Envie uma mensagem via WhatsApp conectado ao WAHA.

O sistema irá:

1. Receber a mensagem
2. Processar intenção
3. Gerar resposta via IA
4. Retornar automaticamente ao usuário

---

## 🧠 Inteligência do Sistema

O diferencial do projeto está no **AIRouter**, que:

* Evita respostas genéricas
* Usa contexto real do cliente
* Controla o tom de voz da empresa
* Garante consistência nas respostas

---

## 🛡️ Fallback Inteligente

Caso o modelo de IA esteja indisponível ou lento:

* O sistema responde com mensagens estratégicas
* Mantém a conversa fluindo
* Evita perda de leads

---

## 📈 Casos de Uso

* Atendimento automático para empresas
* Pré-venda e qualificação de leads
* Suporte ao cliente
* Agendamento de serviços
* Vendas via WhatsApp

---

## 🔥 Roadmap

* [ ] Respostas em streaming (tempo real)
* [ ] Integração com CRM
* [ ] Dashboard de métricas
* [ ] Treinamento customizado do modelo
* [ ] Sistema multiempresa

---

## 🤝 Contribuição

Contribuições são bem-vindas!

1. Fork o projeto
2. Crie uma branch (`feature/nova-feature`)
3. Commit suas alterações
4. Abra um Pull Request

---

## 📄 Licença

Este projeto está sob a licença MIT.

---

## 👁️ Visão de Futuro

O objetivo do NEX AI Chatbot não é apenas responder mensagens.

É criar um **ecossistema de inteligência automatizada**, capaz de:

* Entender pessoas
* Tomar decisões
* Escalar negócios

---

## 💡 Autor

Desenvolvido com foco em automação, inteligência e escala.

---

> “Automatizar não é substituir humanos.
> É liberar o humano para o que realmente importa.”
