from bs4 import BeautifulSoup

def parse_ria(soup: BeautifulSoup):
    cell_list = soup.find_all("div", class_="cell-list__list")

    result = []
    seen_titles = {item["title"] for item in result}

    for cell in cell_list:
        block_elements = cell.find_all("div", class_="cell-list__item")

        for element in block_elements:
            link_element = element.find("a", class_="cell-list__item-link")

            if link_element:
                title = link_element.get("title")
                href = link_element.get("href")
                if title not in seen_titles:
                    seen_titles.add(title)
                    result.append({"title": title, "link": href})
            else:
                continue

    return result