"""
All tables queries
"""

users = """
        CREATE TABLE IF NOT EXISTS users
        (
            id         BIGSERIAL PRIMARY KEY,
            username   VARCHAR(255) NOT NULL,
            password   VARCHAR(128) NOT NULL,
            is_active  BOOLEAN   DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        ) \
        """

groups = """
         CREATE TABLE IF NOT EXISTS groups
         (
             id         BIGSERIAL PRIMARY KEY,
             owner      BIGINT REFERENCES users (id) ON DELETE CASCADE,
             name       VARCHAR(255) NOT NULL,
             password   VARCHAR(128) NOT NULL,
             created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
         ) \
         """

messages = """
           CREATE TABLE IF NOT EXISTS messages
           (
               id         BIGSERIAL PRIMARY KEY,
               user_id    BIGINT REFERENCES users (id) ON DELETE CASCADE,
               group_id   BIGINT REFERENCES groups (id) ON DELETE CASCADE,
               message    VARCHAR(255) NOT NULL,
               created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
           ) \
           """

personal_messages = """
    CREATE TABLE IF NOT EXISTS personal_messages
    (
        id          BIGSERIAL PRIMARY KEY,
        from_user   BIGINT REFERENCES users (id) ON DELETE CASCADE,
        to_user     BIGINT REFERENCES users (id) ON DELETE CASCADE,
        message     VARCHAR(255) NOT NULL,
        created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
"""