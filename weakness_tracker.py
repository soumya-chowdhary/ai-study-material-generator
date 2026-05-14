import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "student.db",
    check_same_thread=False
)

def save_score(topic, score, difficulty):

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO performance
        (topic, score, difficulty)
        VALUES (?, ?, ?)
        """,
        (topic, score, difficulty)
    )

    conn.commit()


def get_weak_topics():

    query = """
    SELECT topic,
    AVG(score) as avg_score
    FROM performance
    GROUP BY topic
    """

    df = pd.read_sql(
        query,
        conn
    )

    weak = df[
        df["avg_score"] < 60
    ]

    return weak