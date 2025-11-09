import re
import requests
import sys
from typing import List, Optional


def extract_hyperlinks(html_text: str) -> List[str]:
    pattern = r'<a\s[^>]*?href\s*=\s*(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))'
    matches = re.findall(pattern, html_text, re.IGNORECASE)
    
    result = []
    for double, single, no_quote in matches:
        if double != "":     
            result.append(double)
        elif single != "":    
            result.append(single)
        else:                 
            result.append(no_quote)
    return result


def get_html_from_user_input() -> str:
    print("Введите HTML-текст (введите пустую строку для завершения):")
    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)
    return "\n".join(lines)


def get_html_from_file(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()


def get_html_from_url(url: str) -> str:
    try:
        if not url.startswith(("http://", "https://")):
            url = "https://" + url
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.ConnectionError:
        print("Не удалось подключиться к сайту. Проверьте URL и наличие интернета.")
        sys.exit(1)
    except requests.exceptions.Timeout:
        print("Превышено время ожидания ответа от сервера.")
        sys.exit(1)
    except requests.exceptions.HTTPError as e:
        print(f"Ошибка HTTP: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Неизвестная ошибка при загрузке URL: {e}")
        sys.exit(1)

    response = requests.get(url)
    response.raise_for_status()
    return response.text


def main():
    print("Выберите источник HTML:")
    print("1. Ввод с клавиатуры")
    print("2. Локальный файл")
    print("3. URL")

    choice = input("Ваш выбор: ").strip()

    html = ""
    if choice == "1":
        html = get_html_from_user_input()
    elif choice == "2":
        file_path = input("Введите путь к файлу: ").strip()
        html = get_html_from_file(file_path)
    elif choice == "3":
        url = input("Введите URL: ").strip()
        html = get_html_from_url(url)
    else:
        print("Неверный выбор.")
        return

    links = extract_hyperlinks(html)
    print(f"\nНайдено {len(links)} гиперссылок:")
    for link in links:
        print(link)
