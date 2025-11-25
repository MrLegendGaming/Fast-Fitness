# ------------------------ Color Code Variables ------------------------
RED = '\033[31m'
GREEN = '\033[32m'
BLUE = '\033[34m'
YELLOW = '\033[93m'
PINK = '\033[95m'
RESET = '\033[0m' # Resets the color
CLEAR = '\033c' # Clears the command line

# ------------------------ Shared UI ------------------------
def show_header():
    print(CLEAR + GREEN + "~~ Welcome to Fast Fitness! ~~" + YELLOW +
          "\n------------------------------------------------------" + RESET)

def prompt(options):
    """Displays a numbered list of options and returns user input."""
    for number, text, color in options:
        print(color + f"[{number}] {text}" + RESET)
    return input(">> ")

# ------------------------ Page Functions ------------------------
def main_menu():
    show_header()
    choice = int(prompt([
        (1, "Staff Management", YELLOW),
        (2, "Classroom Management", GREEN),
        (3, "Logout", RED)
    ]))

    if choice == 1: return "Staff Management"
    if choice == 2: return "Classroom Management"
    if choice == 3:
        show_header()
        print("Bye Bye! 👋")
        exit()

def staff_management():
    show_header()
    choice = int(prompt([
        (1, "Create a new Front Desk or Trainer account", YELLOW),
        (2, "View account details", BLUE),
        (3, "Update an account's details", GREEN),
        (4, "Delete an account", PINK),
        (5, "Go back", RED)
    ]))

    if choice == 5: return None  # Means go back

def classroom_management():
    show_header()
    choice = int(prompt)

# ------------------------ Navigation System ------------------------
pages = ["Main Menu"]

while True:
    current = pages[-1]

    if current == "Main Menu":
        next_page = main_menu()
        if next_page: pages.append(next_page)

    elif current == "Staff Management":
        result = staff_management()
        if result is None: pages.pop()

    elif current == "Classroom Management":
        classroom_management()
