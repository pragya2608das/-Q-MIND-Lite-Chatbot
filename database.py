import sqlite3

conn = sqlite3.connect(
    "mood_history.db",
    check_same_thread=False
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS moods(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    message TEXT,
    emotion TEXT,
    risk TEXT
)
""")

conn.commit()


def save_mood(message, emotion, risk):

    cursor.execute(
        """
        INSERT INTO moods(message, emotion, risk)
        VALUES (?, ?, ?)
        """,
        (message, emotion, risk)
    )

    conn.commit()


def get_history():

    cursor.execute(
        """
        SELECT message, emotion, risk
        FROM moods
        ORDER BY id DESC
        """
    )

    return cursor.fetchall()


def get_emotion_counts():

    cursor.execute(
        """
        SELECT emotion, COUNT(*)
        FROM moods
        GROUP BY emotion
        """
    )

    return cursor.fetchall()


def get_total_conversations():

    cursor.execute(
        "SELECT COUNT(*) FROM moods"
    )

    return cursor.fetchone()[0]