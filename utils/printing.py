import shutil
import textwrap

from core.db_settings import execute_query


def right(text: str):
    RESET = "\033[0m"
    GREEN = "\033[92m"
    width = shutil.get_terminal_size().columns
    start_col = width // 2
    max_line_width = width - start_col

    wrapped_lines = textwrap.wrap(text, width=max_line_width)
    indent = " " * start_col

    for line in wrapped_lines:
        print(f"{indent}{GREEN}{line}{RESET}")


def left(text: str):
    RESET = "\033[0m"
    BLUE = "\033[94m"
    print(f"{BLUE}{text}{RESET}")


def show_messages(messages: list, user_id: int):
    for message in messages:
        if message['user_id'] == user_id:
            right(text=message['message'])
        else:
            query = "SELECT * FROM users WHERE id=%s"
            params: tuple[int] = (message['user_id'],)

            user = execute_query(query=query, params=params, fetch="one")
            username = user['username'] if user else "👤"
            text = f"{username}: {message['message']}"
            left(text=text)