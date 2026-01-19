from core.db_settings import execute_query
from core import models


def init_db():
    execute_query(models.users)
    execute_query(models.groups)
    execute_query(models.messages)
    execute_query(models.personal_messages)