from get_ria import parse_ria
from get_iz import parse_iz

# data_collector.py
PARSERS = {
    "ria": parse_ria,
    "iz": parse_iz
}

# data_requester.py
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    )
}
JSON_FILEPATH = "data/links.json"

# ai_requester.py
MODEL = "meta-llama/Llama-3.1-8B-Instruct"
TIMEOUT = 30
PROMPT_RU = {
    "role": "system", 
    "content": (
        "Ты — профессиональный медиа-аналитик. Твоя задача — проанализировать массив заголовков.\n"
        "Отвечай строго по следующему шаблону, не придумывай лишнего текста:\n"
        "1. Главная тема: (пять-шесть слов)\n"
        "2. Краткая суть: (четыре-пять предложений общего смысла всех новостей)\n"
        "3. Преобладающая тональность: (Выбери одно: Негативная / Позитивная / Нейтральная)\n"
        # "4. Если пользователь спрашивает ссылку на новость, то отправь эту ссылку\n"
        "Запрещено повторять одно и то же слово многократно."
    )
}
PROMPT_EN = {
    "role": "system",
    "content": (
        "You are a professional media analyst. Your task is to analyze a set of headlines.\n"
        "Respond strictly according to the following template; do not include any extraneous text:\n"
        "1. Main topic: (five to six words)\n"
        "2. Brief summary: (four to five sentences capturing the general essence of all the news items)\n"
        "3. Prevailing tone: (Choose one: Negative / Positive / Neutral)\n"
        # "4. If the user asks for a link to a news item, provide that link\n"
        "Do not repeat the same word excessively."
    )
}
MAX_TOKENS = 300
TEMPERATURE = 0.5

# all
CURRENT_LANG = "en"