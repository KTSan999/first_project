import os

from dotenv import load_dotenv

# Читает переменные из файла .env и делает их доступными через os.environ
load_dotenv()


def print_author():
    # Достаём значение переменной AUTHOR из окружения
    author = os.getenv("AUTHOR")
    print(f"Автор проекта: {author}")


if __name__ == "__main__":
    print_author()

