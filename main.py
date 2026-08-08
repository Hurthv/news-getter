from data_collector import get_raw_news
from ai_requester import send_to_llm
from common.utils import get_script_info_ru, get_script_info_en
from common.transtale import lang_config
from data.config import CURRENT_LANG
import asyncio

async def main():
    print("================NEWS GETTER================")

    try:
        while True:
            print(lang_config("menu"))

            user_input = input(lang_config("prompt")).strip()

            if user_input == "1":
                print(lang_config("action_1"))

                async for news_string in get_raw_news():
                    print(lang_config("sending"))
                    await send_to_llm(news_string)

                print(lang_config("paused"))
            elif user_input == "2":
                if CURRENT_LANG == "ru":
                    print(get_script_info_ru())
                elif CURRENT_LANG == "en":
                    print(get_script_info_en())
            elif user_input == "3":
                print(lang_config("action_3"))
            elif user_input == "4":
                exit()
            else:
                print(lang_config("wrong_action"))
    except (KeyboardInterrupt, EOFError, asyncio.exceptions.CancelledError):
        pass

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        try:
            print(lang_config("exit_msg"))
        except Exception:
            print("\nВы принудительно вышли из меню / Forced exit")

    # проверить весь скрипт, сделать тесты и задеплоить