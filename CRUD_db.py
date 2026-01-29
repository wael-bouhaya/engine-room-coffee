import sqlite3
from pathlib import Path

def get_connection():
    """Returns the database connection."""

    db = sqlite3.connect('coffee_log.db')
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON;")
    return db

def init_db():
    """Initializes the database with required tables."""
    
    db = get_connection()

    schema_file = Path("coffee_schema.sql")

    with open(schema_file, "r", encoding="utf-8") as f:
        schema_sql = f.read()

    try:
        db.executescript(schema_sql)
    except sqlite3.Error as e:
        print("Schema initialization error:", e)

    db.commit()
    db.close()

def list_beans():
    """Lists all coffee beans in the inventory."""

    db = get_connection()

    cursor = db.execute('SELECT bean_id, name, origin, roast_level FROM beans')

    print("\nAvailable Coffee Beans:")
    for row in cursor:
        print(f"ID: {row['bean_id']} | Name: {row['name']} | Origin: {row['origin']} | Roast: {row['roast_level']}")

    db.close()

def add_new_bean(name, origin, roast_level):
    """Adds a new coffee bean to the database."""

    db = get_connection()   

    try:
        db.execute(
            "INSERT INTO beans (name, origin, roast_level) VALUES (?, ?, ?)",
            (name, origin, roast_level)
        )
        db.commit()
        print(f"{name} added to the inventory.")

    except sqlite3.IntegrityError as e:
        print("Database error:", e)

    finally:
        db.close()


def update_bean(bean_id, name, origin, roast_level):
    """Updates details of an existing coffee bean."""

    db = get_connection()

    try:
        cursor = db.execute(
            """
            UPDATE beans
            SET name = ?, origin = ?, roast_level = ?
            WHERE bean_id = ?
            """,
            (name, origin, roast_level, bean_id)
        )

        db.commit()

        if cursor.rowcount == 0:
            print("No bean found with this ID.")
        else:
            print(f"Bean ID {bean_id} updated successfully.")

    except sqlite3.IntegrityError as e:
        print("Database error:", e)

    finally:
        db.close()

def delete_bean(bean_id):
    """Deletes a coffee bean from the database."""

    db = get_connection()

    try:
        cursor = db.execute(
            "DELETE FROM beans WHERE bean_id = ?",
            (bean_id,)
        )

        db.commit()

        if cursor.rowcount == 0:
            print("No bean found with this ID.")
        else:
            print(f"Bean ID {bean_id} deleted successfully.")
            print("All related brew sessions were also deleted.")

    except sqlite3.IntegrityError as e:
        print("Database error:", e)

    finally:
        db.close()

def log_brew_sessions(bean_id, brew_method, brew_date, focus_score):
    """Logs a new brewing session via the specified coffee bean."""

    db = get_connection() 

    try:
        db.execute('''
            INSERT INTO brew_sessions (bean_id, brew_method, brew_date, focus_score)
            VALUES (?, ?, ?, ?)
            ''', (bean_id, brew_method, brew_date, focus_score)
        )

        db.commit()
        print(f"Brew session logged for bean ID {bean_id} using {brew_method}.")
    except sqlite3.IntegrityError as e:
        print("Database error:", e)

    finally:
        db.close()

def view_history():
    """Displays the brewing history with bean details."""

    db = get_connection()

    # Fetches brewing sessions with associated bean details
    cursor = db.execute('''
        SELECT 
            b.name name, b.origin origin, b.roast_level roast_level, 
            bs.brew_method brew_method, bs.brew_date brew_date, bs.focus_score focus_score
        FROM brew_sessions bs
        JOIN beans b ON bs.bean_id = b.bean_id
        ORDER BY bs.brew_date DESC
    ''')

    # Prints brewing history
    for row in cursor:
        print(
            f"Bean: {row['name']} | Origin: {row['origin']} | Roast: {row['roast_level']} | "
            f"Method: {row['brew_method']} | Date: {row['brew_date']} | Focus: {row['focus_score']}"
        )
    
    db.close()

def get_productivity_stats():
    """Calculates and displays the Average Focus Score per Brew Method."""

    db = get_connection()

    # Fetches average focus scores grouped by brew method
    cursor = db.execute('''
        SELECT
            brew_method,
            AVG(focus_score) avg_focus_score,
            COUNT(*) brew_count
        FROM brew_sessions
        GROUP BY brew_method
    ''')

    # Prints productivity statistics
    for row in cursor:
        avg = row["avg_focus_score"] or 0 # Handles NULL case
        print(f"Method: {row['brew_method']} | Average Focus Score: {avg:.2f} | Brews: {row['brew_count']}")
    
    db.close()