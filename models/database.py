import sqlite3

DATABASE_NAME = "database.db"


def get_connection():
    """
    Creates a database connection.
    """
    conn = sqlite3.connect(DATABASE_NAME)

    conn.row_factory = sqlite3.Row

    return conn


def initialize_database():
    """
    Creates investigations table if it does not exist.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS investigations (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            ip TEXT NOT NULL,

            country TEXT,

            city TEXT,

            organization TEXT,

            threat_level TEXT,

            abuse_score INTEGER,

            investigated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()

    conn.close()
    
def save_investigation(
    ip,
    country,
    city,
    organization,
    threat_level,
    abuse_score
):
    """
    Saves investigation results.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO investigations (
            ip,
            country,
            city,
            organization,
            threat_level,
            abuse_score
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        ip,
        country,
        city,
        organization,
        threat_level,
        abuse_score
    ))

    conn.commit()

    conn.close()
    
def get_all_investigations():
    """
    Returns all investigations.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM investigations
        ORDER BY investigated_at DESC
    """)

    investigations = cursor.fetchall()

    conn.close()

    return investigations

def delete_investigation(record_id):
    """
    Deletes a record by ID.
    """

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM investigations
        WHERE id = ?
    """, (record_id,))

    conn.commit()

    conn.close()
    
def get_dashboard_stats():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) as total
        FROM investigations
    """)

    total = cursor.fetchone()["total"]

    cursor.execute("""
        SELECT COUNT(*) as count
        FROM investigations
        WHERE threat_level='HIGH'
    """)

    high = cursor.fetchone()["count"]

    cursor.execute("""
        SELECT COUNT(*) as count
        FROM investigations
        WHERE threat_level='MEDIUM'
    """)

    medium = cursor.fetchone()["count"]

    cursor.execute("""
        SELECT COUNT(*) as count
        FROM investigations
        WHERE threat_level='LOW'
    """)

    low = cursor.fetchone()["count"]

    conn.close()

    return {
        "total": total,
        "high": high,
        "medium": medium,
        "low": low
    }