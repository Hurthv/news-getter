import json
from data.config import MODEL, TIMEOUT, TEMPERATURE, MAX_TOKENS

def get_links(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data
    except (FileNotFoundError, json.JSONDecodeError) as e:
        return {}

def get_script_info_ru():
    return f'''\nИспользуется модель: {MODEL}
Таймаут между запросами модели: {TIMEOUT}
Температура модели: {TEMPERATURE}
Максимальное количество токенов: {MAX_TOKENS}'''

def get_script_info_en():
    return f'''\nModel used: {MODEL}
Timeout between model requests: {TIMEOUT}
Model temperature: {TEMPERATURE}
Maximum number of tokens: {MAX_TOKENS}
'''

def load_translations():
    path = "data/translations.json"
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return{"ru": {}, "en": {}}