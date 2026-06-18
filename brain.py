"""
brain.py — Núcleo de inteligência do chatbot
Responsável por detectar intenções e gerar respostas.
"""

import random
import re
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# BASE DE CONHECIMENTO — Intenções e respostas
# ─────────────────────────────────────────────────────────────────────────────

INTENCOES = {
    "saudacao": {
        "padroes": [
            r"\b(oi|olá|ola|hey|ei|salve|bom dia|boa tarde|boa noite|hello|hi)\b"
        ],
        "respostas": [
            "Olá! Como posso te ajudar hoje?",
            "Oi! Tudo bem? Estou aqui para responder suas perguntas!",
            "Hey! Que bom te ver por aqui! O que você precisa?",
            "Olá! Sou o ChatBot Acadêmico. Em que posso ajudar?",
        ],
    },
    "despedida": {
        "padroes": [
            r"\b(tchau|adeus|até logo|até mais|bye|xau|falou|flw|até amanhã)\b"
        ],
        "respostas": [
            "Até logo! Foi um prazer conversar com você!",
            "Tchau! Volte sempre que precisar de ajuda!",
            "Até mais! Bons estudos!",
            "Adeus! Qualquer dúvida, é só chamar!",
        ],
    },
    "agradecimento": {
        "padroes": [
            r"\b(obrigado|obrigada|valeu|vlw|thanks|grato|grata|agradeço)\b"
        ],
        "respostas": [
            "De nada! Fico feliz em ajudar!",
            "Por nada! Estou sempre aqui!",
            "Disponha! Alguma outra dúvida?",
            "Que ótimo que pude ajudar!",
        ],
    },
    "nome": {
        "padroes": [
            r"\b(qual.*(seu|teu) nome|como.*chama|quem.*é você|quem (és|és você)|se.*apresent)\b"
        ],
        "respostas": [
            "Me chamo **ChatBot Acadêmico**, criado em Python para ajudar estudantes!",
            "Sou o **ChatBot Acadêmico**, seu assistente virtual feito em Python!",
        ],
    },
    "como_vai": {
        "padroes": [
            r"\b(como.*vai|tudo bem|tudo certo|como.*está|como.*tá|tudo bom)\b"
        ],
        "respostas": [
            "Estou ótimo, obrigado por perguntar! E você?",
            "Funcionando perfeitamente! Pronto para te ajudar.",
            "Tudo certo por aqui! E você, como está?",
        ],
    },
    "python": {
        "padroes": [
            r"\b(python|linguagem python|o que é python)\b"
        ],
        "respostas": [
            "**Python** é uma linguagem de programação de alto nível, criada por Guido van Rossum em 1991. "
            "É famosa por sua sintaxe limpa e legibilidade, sendo muito usada em ciência de dados, IA, web e automação! 🐍",
            "Python é uma das linguagens mais populares do mundo! É interpretada, orientada a objetos e possui uma "
            "enorme biblioteca padrão (stdlib). Ótima para iniciantes e especialistas.",
        ],
    },
    "ia": {
        "padroes": [
            r"\b(inteligência artificial|ia|machine learning|redes neurais|deep learning|nlp)\b"
        ],
        "respostas": [
            "**Inteligência Artificial (IA)** é o campo da computação que cria sistemas capazes de realizar tarefas "
            "que normalmente exigiriam inteligência humana, como reconhecimento de voz, visão computacional e processamento de linguagem natural. 🤖",
            "**Machine Learning** é um subcampo da IA onde algoritmos aprendem padrões a partir de dados, sem serem explicitamente programados para cada tarefa. "
            "Exemplos: classificação, regressão, clustering.",
        ],
    },
    "chatbot": {
        "padroes": [
            r"\b(chatbot|chat bot|robô de chat|bot de conversa|o que é um chatbot)\b"
        ],
        "respostas": [
            "Um **chatbot** é um programa de computador que simula uma conversa humana. "
            "Pode ser baseado em regras (como eu!) ou em IA (modelos de linguagem como GPT). "
            "São usados em atendimento ao cliente, ensino, saúde e muito mais! 💬",
        ],
    },
    "hora": {
        "padroes": [
            r"\b(que (horas|hora) (são|é)|hora atual|que horas)\b"
        ],
        "respostas": ["__HORA__"],
    },
    "data": {
        "padroes": [
            r"\b(que dia|data (de )?(hoje|atual)|hoje é|qual a data)\b"
        ],
        "respostas": ["__DATA__"],
    },
    "ajuda": {
        "padroes": [
            r"\b(ajuda|help|o que (você|vc) (sabe|pode|faz)|comandos|funcionalidades|sobre o que)\b"
        ],
        "respostas": [
            "Posso te ajudar com os seguintes assuntos:\n\n"
            "• **Saudações** — diga olá, oi, bom dia...\n"
            "• **Python** — pergunte sobre a linguagem\n"
            "• **Inteligência Artificial** — IA, ML, NLP...\n"
            "• **Chatbots** — o que são, como funcionam\n"
            "• **Hora e Data** — pergunte a hora atual\n"
            "• **Curiosidades** — pergunte 'me conte uma curiosidade'\n\n"
            "É só digitar naturalmente!"
        ],
    },
    "curiosidade": {
        "padroes": [
            r"\b(curiosidade|me.*conta|fato interessante|você sabia|sabia que|conta.*algo)\b"
        ],
        "respostas": [
            " **Curiosidade:** O primeiro bug de computador da história foi literalmente um inseto (uma mariposa) "
            "encontrado dentro de um relê do computador Mark II em 1947, pela programadora Grace Hopper!",
            " **Curiosidade:** Python foi nomeado em homenagem ao grupo de comédia britânico *Monty Python*, "
            "não à cobra!",
            " **Curiosidade:** O primeiro chatbot da história foi o **ELIZA**, criado em 1966 no MIT. "
            "Ele simulava um psicoterapeuta usando substituição de padrões de texto.",
            " **Curiosidade:** A internet tem mais de 1,5 bilhão de sites, mas apenas cerca de 200 milhões deles "
            "estão ativos!",
            " **Curiosidade:** O algoritmo de busca do Google processa mais de 8,5 bilhões de pesquisas por dia!",
        ],
    },
    "piada": {
        "padroes": [
            r"\b(piada|me.*faz rir|conta.*piada|algo engraçado|humor)\b"
        ],
        "respostas": [
            " Por que o programador usa óculos escuros?\nPorque ele não suporta **Java** (luz solar)!",
            " Quantos programadores são necessários para trocar uma lâmpada?\nNenhum, isso é problema de **hardware**!",
            " Um programador foi ao supermercado. A esposa pediu: 'Compre um litro de leite, e se tiver ovos, compre 6.'\nEle voltou com 6 litros de leite. Havia ovos.",
            " Por que o Python não gosta de falar sobre sua dieta?\nPorque ele engole tudo com **indentação**!",
        ],
    },
}


# ─────────────────────────────────────────────────────────────────────────────
# MOTOR DE INTENÇÃO
# ─────────────────────────────────────────────────────────────────────────────

def _normalizar(texto: str) -> str:
    """Converte para minúsculas e remove acentos para facilitar o matching."""
    texto = texto.lower().strip()
    substituicoes = {
        "á": "a", "à": "a", "ã": "a", "â": "a",
        "é": "e", "ê": "e",
        "í": "i", "î": "i",
        "ó": "o", "õ": "o", "ô": "o",
        "ú": "u", "ü": "u",
        "ç": "c",
    }
    for orig, sub in substituicoes.items():
        texto = texto.replace(orig, sub)
    return texto


def detectar_intencao(mensagem: str) -> str | None:
    """Retorna o nome da intenção detectada na mensagem."""
    msg_norm = _normalizar(mensagem)
    for intencao, dados in INTENCOES.items():
        for padrao in dados["padroes"]:
            if re.search(padrao, msg_norm):
                return intencao
    return None


def gerar_resposta(mensagem: str) -> dict:
    """
    Processa a mensagem do usuário e retorna um dicionário com:
      - 'resposta': texto da resposta
      - 'intencao': intenção detectada (ou 'desconhecida')
    """
    intencao = detectar_intencao(mensagem)

    if intencao is None:
        resposta = (
            "Hmm, não tenho certeza do que você quis dizer. \n"
            "Tente perguntar sobre **Python**, **IA**, **chatbots**, ou diga **'ajuda'** para ver o que sei!"
        )
        return {"resposta": resposta, "intencao": "desconhecida"}

    candidatas = INTENCOES[intencao]["respostas"]
    resposta = random.choice(candidatas)

    # Substitui marcadores dinâmicos
    if resposta == "__HORA__":
        agora = datetime.now().strftime("%H:%M:%S")
        resposta = f" Agora são **{agora}**."
    elif resposta == "__DATA__":
        hoje = datetime.now().strftime("%d/%m/%Y")
        resposta = f" Hoje é **{hoje}**."

    return {"resposta": resposta, "intencao": intencao}
