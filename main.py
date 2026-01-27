from CRUD_db import (
    init_db,
    add_new_bean,
    log_brew_sessions,
    view_history,
    get_productivity_stats
)

import datetime

def main():
    # Initialize the database
    init_db()

    # CLI Menu - Coffee Inventory System
    while True:

        print("\nEngine Room - Coffee Inventory System")
        print("1. Add New Coffee Bean")
        print("2. Log Brew Session")
        print("3. View Brewing History")
        print("4. View Productivity Stats")
        print("5. Exit")

        choice = input("Select an option (1-5): ").strip()

        match choice:
            case "1":
                name = input("Enter bean name: ")
                origin = input("Enter bean origin: ")
                roast_level = input("Enter roast level (Light, Medium, Medium-Dark, Dark): ")
                add_new_bean(name, origin, roast_level)

            case "2":
                bean_id = int(input("Enter bean ID: "))
                brew_method = input("Enter brew method: ")
                brew_date = input("Enter brew date (YYYY-MM-DD) or leave blank for today: ")
                if not brew_date:
                    brew_date = datetime.date.today().isoformat()
                focus_score = int(input("Enter focus score (1-10): "))
                log_brew_sessions(bean_id, brew_method, brew_date, focus_score)

            case "3":
                view_history()

            case "4":
                get_productivity_stats()

            case "5":
                print("Exiting the Menu...")
                break

            case _:
                print("Invalid option! Please try again.")


if __name__ == "__main__":
    main()

    
