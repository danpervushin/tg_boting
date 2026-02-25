import requests
from requests import Response

def get_random_cat_url() -> str:
    """
    Функция для получения ссылки на рандомного кота. Возвращает ссылку на фото
    """
    url = "https://api.thecatapi.com/v1/images/search"
    response: Response = requests.get(url=url)

    cat_url = response.json()[0]['url']
    return cat_url


if __name__ == '__main__':
    print(get_random_cat_url())
