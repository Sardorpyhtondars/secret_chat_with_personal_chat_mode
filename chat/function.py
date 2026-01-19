from auth import registration
from core.db_settings import execute_query
from utils.printing import show_messages


def create_new_group():
    name: str = input('Group name: ')
    password: str = input("Group password: ")

    query: str = 'INSERT INTO groups (owner,name,password) VALUES (%s,%s,%s)'
    params: tuple[int, str, str] = (registration.active_user['id'], name, password)

    if execute_query(query=query, params=params):
        print(f'Group created ')
    else:
        print(f'Something went wrong,try again later')


def show_my_groups():
    query: str = """SELECT *
                    FROM groups
                    WHERE owner = %s
                    ORDER BY id DESC
                 """
    params: tuple[int] = (registration.active_user['id'],)
    my_groups = execute_query(query=query, params=params, fetch='all')

    if my_groups:
        for item in my_groups:
            item = dict(item)
            print(f"ID: {item['id']}]\tName: {item['name']}\tPassword: {item['password']}")
    else:
        print('No groups yet')


def send_message_menu(user_id: int, group_id: int):
    query1 = "SELECT * FROM messages WHERE group_id=%s ORDER BY created_at LIMIT 20"
    params1: tuple[int] = (group_id,)

    messages = execute_query(query=query1, params=params1, fetch="all")
    if not messages:
        print("No messages yet!")
    else:
        show_messages(messages=messages, user_id=user_id)

    print("Press q to back....")
    message = input("Enter your message: ")
    if message == "q":
        return "back_to_menu"
    elif message == " ":
        return send_message_menu(user_id, group_id)
    else:
        query2 = "INSERT INTO messages (user_id, group_id, message) VALUES (%s, %s, %s)"
        params2: tuple[int, int, str] = (user_id, group_id, message,)
        execute_query(query=query2, params=params2)
        return send_message_menu(user_id, group_id)


def join_group():
    user_id = registration.active_user["id"]
    group_id = int(input("Group id: "))

    query1 = "SELECT * FROM groups WHERE id=%s"
    params1: tuple[int] = (group_id,)

    group = execute_query(query=query1, params=params1, fetch="one")
    if not group:
        print("Group not found")
        return join_group()

    password = input("Password: ")
    if group['password'] != password:
        print("Wrong password")
        return join_group()

    return send_message_menu(user_id=user_id, group_id=group_id)

def check_user(user_id: int):
    query = "SELECT * FROM users WHERE id=%s"
    params: tuple[int] = (user_id,)
    return execute_query(query=query, params=params, fetch="one")

def personal_chat_menu(my_id: int, other_id: int):
    query = """
        SELECT * FROM personal_messages
        WHERE (from_user=%s AND to_user=%s)
           OR (from_user=%s AND to_user=%s)
        ORDER BY created_at
        LIMIT 20
    """
    params = (my_id, other_id, other_id, my_id)
    messages = execute_query(query=query, params=params, fetch="all")

    if not messages:
        print("No messages yet")
    else:
        for msg in messages:
            if msg['from_user'] == my_id:
                print(f"{my_id}: {msg['message']}")
            else:
                user = check_user(msg['from_user'])
                print(f"{user['username']}: {msg['message']}")

    print("Press q to back")
    text = input("Message: ")

    if text == "q":
        return "back"
    elif text == " ":
        return personal_chat_menu(my_id, other_id)
    else:
        send_personal_message(my_id, other_id, text)
        return personal_chat_menu(my_id, other_id)

def send_personal_message(from_user: int, to_user: int, text: str):
    query = """
        INSERT INTO personal_messages (from_user, to_user, message)
        VALUES (%s, %s, %s)
    """
    params = (from_user, to_user, text)
    execute_query(query=query, params=params)

def start_personal_chat():
    my_id = registration.active_user['id']
    other_id = int(input("Enter user id: "))

    if other_id == my_id:
        print("You cannot write to yourself")
        return

    user = check_user(other_id)
    if not user:
        print("User not found")
        return

    return personal_chat_menu(my_id, other_id)
