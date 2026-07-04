import requests
import os
from bs4 import BeautifulSoup

url = 'https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub'


def draw(data):
    if not data:
        print("No coordinates provided!")
        return

    max_x = max(item[0] for item in data)
    max_y = max(item[1] for item in data)

    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    for x, y, char in data:
        if x >= 0 and y >= 0:
            grid[y][x] = char


    output_string = "\n".join("".join(row) for row in grid)
    print(output_string)

def main(url):

    response = requests.get(url)

    soup = BeautifulSoup(response.text, 'html.parser')
    table = soup.find('table')

    data = []

    for tr in table.find_all("tr")[1:]:
        cells = [td.text.strip() for td in tr.find_all("td")]
        data.append((int(cells[0]),int(cells[2]),cells[1]))
    return draw(data)
main(url)
