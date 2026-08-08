from bs4 import BeautifulSoup

def parse_iz(soup: BeautifulSoup):
    col_news = soup.find_all("div", class_="four-col-news__list__row")

    result = []
    
    for news_blocks in col_news:
        card_items = news_blocks.find_all("div", class_="node__cart__item")

        for card in card_items:
            href_a = card.find("a", class_="node__cart__item__inside")

            if href_a:
                href = href_a.get("href")

            title_element = card.find("div", class_="node__cart__item__inside__info__title")
            if title_element:
                title = title_element.find("span")

            if title and href:
                result.append({"title": title.text, "link": href})

    return result