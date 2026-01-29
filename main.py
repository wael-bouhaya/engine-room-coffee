from CRUD_db import (
    init_db,
    list_beans,
    add_new_bean,
    log_brew_sessions,
    view_history,
    get_productivity_stats,
    update_bean,
    delete_bean
)

import datetime

VALID_ROAST_LEVELS = ["Light", "Medium", "Medium-Dark", "Dark"]

def main():
    """CLI Menu - Coffee Inventory System"""

    # Initializes the database
    init_db()

    while True:

        print("\n" + "="*40)
        print("Engine Room - Coffee Inventory System")
        print("="*40)

        print("""
              1. Add New Coffee Bean\n
              2. Log Brew Session\n
              3. View Brewing History\n
              4. View Productivity Stats\n
              5. Update Existing Bean\n
              6. Delete Coffee Bean\n
              7. Exit
              """)
        print("="*45, "\n")

        choice = input("Select an option (1-7): ").strip()

        match choice:
            case "1":
                name = input("Enter bean name: ").strip()
                if not name:
                    print("Bean name cannot be empty.")
                    continue

                origin = input("Enter bean origin: ").strip()
                if not origin:
                    print("Bean origin cannot be empty.")
                    continue

                roast_level = input("Enter roast level (Light, Medium, Medium-Dark, Dark): ").strip().title()
                if roast_level not in VALID_ROAST_LEVELS:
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

                brew_method = input("Enter brew method: ").strip()
                if not brew_method:
                    print("Brew method cannot be empty.")
                    continue

                brew_date = input("Enter brew date (YYYY-MM-DD) or leave blank for today: ").strip()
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
                list_beans()

                try:
                    bean_id = int(input("Enter the ID of the bean to update: "))
                except ValueError:
                    print("Invalid bean ID. Please enter a number.")
                    continue

                name = input("Enter new bean name: ").strip()
                if not name:
                    print("Bean name cannot be empty.")
                    continue

                origin = input("Enter new bean origin: ").strip()
                if not origin:
                    print("Bean origin cannot be empty.")
                    continue

                roast_level = input("Enter new roast level (Light, Medium, Medium-Dark, Dark): ").strip().title()
                if roast_level not in VALID_ROAST_LEVELS:
                    print("Invalid roast level. Please enter one of: Light, Medium, Medium-Dark, Dark.")
                    continue

                update_bean(bean_id, name, origin, roast_level)
            
            case "6":
                list_beans()

                try:
                    bean_id = int(input("Enter the ID of the bean to delete: "))
                except ValueError:
                    print("Invalid bean ID. Please enter a number.")
                    continue

                confirm = input(
                    "This will delete the bean AND all its brew sessions. "
                    "Type YES to confirm: "
                ).strip()   

                if confirm != "YES":
                    print("Deletion cancelled.")
                    continue

                delete_bean(bean_id)

            case "7":
                print("Exiting the Menu...")
                break

            case _:
                print("Invalid option! Please try again.")


if __name__ == "__main__":
    main()

    
