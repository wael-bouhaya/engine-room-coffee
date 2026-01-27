-- Enable foreign key support
PRAGMA foreign_keys = ON;

-- Table to store coffee bean information
CREATE TABLE IF NOT EXISTS beans(
    bean_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    origin TEXT,
    roast_level TEXT CHECK(roast_level IN ('Light', 'Medium', 'Medium-Dark', 'Dark')),
);

-- Table to store brew session information
CREATE TABLE IF NOT EXISTS brew_sessions(
    brew_id INTEGER PRIMARY KEY,
    bean_id INTEGER,
    brew_method TEXT NOT NULL,
    brew_date TEXT NOT NULL 
        CHECK (strftime('%Y-%m-%d', brew_date) IS NOT NULL),
    focus_score INTEGER CHECK(focus_score BETWEEN 1 AND 10),  

    CONSTRAINT brew_sessions_bean_id_fk 
        FOREIGN KEY (bean_id)
        REFERENCES beans(bean_id) 
        ON DELETE CASCADE
);

-- Indexes for performance optimization (bean ID and brew date)
CREATE INDEX IF NOT EXISTS idx_brew_sessions_bean_id 
    ON brew_sessions(bean_id);
    
CREATE INDEX IF NOT EXISTS idx_brew_sessions_date 
    ON brew_sessions(brew_date DESC);