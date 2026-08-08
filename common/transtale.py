from common.utils import load_translations
from data.config import CURRENT_LANG

TRANSLATIONS = load_translations()

def lang_config(key: str) -> str:
    langd = TRANSLATIONS.get(CURRENT_LANG, TRANSLATIONS["ru"])
    return langd.get(key, TRANSLATIONS["ru"].get(key, key))