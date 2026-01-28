# ☕ Engine Room: Coffee & Productivity Tracker

Track your coffee beans, log brew sessions, and analyze the relationship between your coffee choices and coding productivity.

## Table of Contents
- [About](#about)
- [Features](#features)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Contributing](#contributing)

## About

**Engine Room** is a relational database application designed for engineers who want to understand the science behind their perfect brew. This tool links specific coffee bean profiles to individual brewing sessions, enabling data-driven insights into which roast levels and brewing methods result in peak productivity.

As engineers, coffee is the fuel for late-night debugging sessions. This project tracks that fuel source systematically.

## Features

- **Bean Inventory Management**: Add, view, update, and delete coffee beans with details about origin and roast level
- **Brew Session Logging**: Record each brew with method, date, and a focus score (1-10) to track mental clarity
- **Brewing History**: View all historical brew sessions and their associated productivity metrics
- **Productivity Analytics**: Generate statistics on brew performance to identify your optimal coffee combinations
- **Relational Database**: Structured SQLite database with foreign keys ensuring data integrity
- **Input Validation**: Comprehensive validation for roast levels, dates, and focus scores

## Getting Started

### Prerequisites

- Python 3.7 or higher
- SQLite3 (typically included with Python)

### Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/engine-room-coffee.git
cd engine-room-coffee
```

2. Ensure you have Python installed:
```bash
python --version
```

3. Run the application:
```bash
python main.py
```

The application will automatically initialize the SQLite database (`coffee_log.db`) on first run using the schema defined in `coffee_schema.sql`.

## Usage

Launch the application and interact with the CLI menu:

```bash
python main.py
```

### Available Options

1. **Add New Coffee Bean** - Register a new coffee bean to your inventory
   - Provide bean name, origin, and roast level (Light, Medium, Medium-Dark, Dark)
   
2. **Log Brew Session** - Record a brewing session
   - Select a bean from inventory
   - Enter brew method (e.g., "Espresso", "French Press", "Pour Over")
   - Specify brew date (defaults to today)
   - Rate your focus level (1-10 scale)

3. **View Brewing History** - Display all logged brew sessions with timestamps and focus scores

4. **View Productivity Stats** - Analyze statistics on brew performance
   - See which beans and methods correlate with higher focus scores

5. **Update Existing Bean** - Modify bean details (name, origin, roast level)

6. **Delete Coffee Bean** - Remove a bean from inventory

7. **Exit** - Close the application

### Example Workflow

```
1. Add a new bean: "Ethiopian Yirgacheffe" from "Ethiopia" with "Medium" roast
2. Log a brew session: Use method "Pour Over" today with focus score 8
3. View your brewing history to track patterns
4. Update bean details if needed
5. Check productivity stats to see which beans boost your focus
```

## Project Structure

- **main.py** - CLI interface and menu logic
- **CRUD_db.py** - Database operations (Create, Read, Update, Delete)
- **coffee_schema.sql** - Database schema with beans and brew_sessions tables

## Tech Stack

- **Language**: Python
- **Database**: SQLite3
- **Concepts**: Relational mapping, foreign keys, SQL querying

## Support

For issues, questions, or suggestions:
- Open an issue on the GitHub repository
- Review existing code documentation in source files
- Check the database schema in `coffee_schema.sql` for data structure details

## Contributing

Contributions are welcome! To contribute:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Commit your changes (`git commit -m 'Add your feature'`)
4. Push to the branch (`git push origin feature/your-feature`)
5. Open a Pull Request

Please ensure your code:
- Follows PEP 8 style guidelines
- Includes appropriate input validation
- Maintains the existing database structure
- Handles errors gracefully

## License

This project is open source and available under the MIT License. See the [LICENSE](LICENSE) file for details.

---

*Engineered with ☕ and dedication to productivity.*