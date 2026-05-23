from sqlalchemy import text
from datetime import datetime
from src.database.connection import get_engine

engine = get_engine()


# =========================================
# GET LAST RUN
# =========================================

def get_last_run():

    query = """
    SELECT last_run
    FROM pipeline_state
    ORDER BY id DESC
    LIMIT 1
    """

    with engine.connect() as connection:

        result = connection.execute(text(query)).fetchone()

        if result:
            return result[0]

        return None


# =========================================
# UPDATE LAST RUN
# =========================================

def update_last_run():

    now = datetime.now()

    query = """
    INSERT INTO pipeline_state (last_run)
    VALUES (:now)
    """

    with engine.connect() as connection:

        connection.execute(
            text(query),
            {"now": now}
        )

        connection.commit()