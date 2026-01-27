import sqlite3

# Connect to SQLite database
db = sqlite3.connect('coffee_log.db')

# Create tables for coffee beans and brewing records
db.execute('''
    CREATE TABLE IF NOT EXISTS beans(
        bean_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        origin TEXT,
        roast_level TEXT
    )
''')

db.execute('''
    CREATE TABLE IF NOT EXISTS brew_sessions(
        brew_id INTEGER PRIMARY KEY,
        bean_id INTEGER,
        brew_method TEXT NOT NULL,
        brew_date TEXT NOT NULL,
        focus_score INTEGER,
           
        CONSTRAINT brews_bean_id_fk FOREIGN KEY (bean_id)
        REFERENCES beans(bean_id) ON DELETE CASCADE
    )
''')

def add_new_bean(name, origin, roast_level):
    """Adds a new coffee bean to the database."""

    db.execute('''
        INSERT INTO beans (name, origin, roast_level)
        VALUES (?, ?, ?)
        ''', (name, origin, roast_level)
    )
    db.commit()

    print(f"{name} added to the inventory.")

def log_brew_sessions(bean_id, brew_method, brew_date, focus_score):
    """Logs a new brewing session via the specified coffee bean."""

    db.execute('''
        INSERT INTO brew_sessions (bean_id, brew_method, brew_date, focus_score)
        VALUES (?, ?, ?, ?)
        ''', (bean_id, brew_method, brew_date, focus_score)
    )
    db.commit()

    print(f"Brew session logged for bean ID {bean_id} using {brew_method}.")

def view_history():
    """Displays the brewing history with bean details."""

    db.row_factory = sqlite3.Row
    # Fetch brewing sessions with associated bean details
    cursor = db.execute('''
        SELECT 
            b.name name, b.origin origin, b.roast_level roast_level, 
            bs.brew_method brew_method, bs.brew_date brew_date, bs.focus_score focus_score
        FROM brew_sessions bs
        JOIN beans b ON bs.bean_id = b.bean_id
        ORDER BY bs.brew_date DESC
    ''')

    # Print brewing history
    for row in cursor:
        print(f"Bean: {row['name']} | Origin: {row['origin']} | Roast: {row['roast_level']} | ")
    
    db.close()

def get_productivity_stats():
    """Calculates and displays the Average Focus Score per Brew Method."""

    db.row_factory = sqlite3.Row
    # Fetch average focus scores grouped by brew method
    cursor = db.execute('''
        SELECT
            brew_method,
            AVG(focus_score) avg_focus_score,
            COUNT(*) brew_count
        FROM brew_sessions
        GROUP BY brew_method
    ''')

    # Print productivity statistics
    for row in cursor:
        print(f"Method: {row['brew_method']} | Average Focus Score: {row['avg_focus_score']:.2f} | Brews: {row['brew_count']}")
    
    db.close()


    
