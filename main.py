from CRUD_db import (
    init_db,
    add_new_bean,
    list_beans,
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
                if roast_level not in ["Light", "Medium", "Medium-Dark", "Dark"]:
                    print("Invalid roast level. Please enter one of: Light, Medium, Medium-Dark, Dark.")
                    continue

                add_new_bean(name, origin, roast_level)

            case "2":
                list_beans()

                try:
                    bean_id = int(input("Enter bean ID: "))
                except ValueError:
                    print("Invalid bean ID. Please enter a number.")
                    continue

                brew_method = input("Enter brew method: ")

                brew_date = input("Enter brew date (YYYY-MM-DD) or leave blank for today: ")
                if not brew_date:
                    brew_date = datetime.date.today().isoformat()
                else:
                    try:
                        datetime.date.fromisoformat(brew_date)
                    except ValueError:
                        print("Invalid date format. Use YYYY-MM-DD.")
                        continue
                
                try:
                    focus_score = int(input("Enter focus score (1-10): "))
                except ValueError:
                    print("Invalid focus score. Please enter a number between 1 and 10.")
                    continue
                if focus_score < 1 or focus_score > 10:
                    print("Focus score must be between 1 and 10.")
                    continue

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

    
