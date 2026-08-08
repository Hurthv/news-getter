from bs4 import BeautifulSoup
from data_requester import tasker
from data.config import PARSERS
from common.transtale import lang_config

async def get_raw_news():
    async for site_data in tasker():
        name = site_data["name"]
        html = site_data["html"]

        if html.startswith("Error:"):
            print(f"Ошибка при скачивании/Download error: {name}; {html}")
            continue

        soup = BeautifulSoup(html, "lxml")

        parser_func = PARSERS.get(name)

        if parser_func:
            pars_data = parser_func(soup)
            if not pars_data:
                print(f"[{name}] Парсер вернул пустой список/The parser returned an empty list..")
                continue
        else:
            print(f"Нет парсера для сайта/There is no parser for the site.: {name}")

        result_data = "; ".join([f"{lang_config('llm_res')}: {item['title']}, {item['link']}" for item in pars_data])

        if result_data.strip():
            yield result_data