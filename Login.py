# ------------------------ Color Code Variables ------------------------
RED = '\033[31m'
GREEN = '\033[32m'
BLUE = '\033[34m'
YELLOW = '\033[93m'
PINK = '\033[95m'
RESET = '\033[0m' # Resets all formatting to default
CLEAR = '\033c' # Clears the command line

# ------------------------ Variables ------------------------
users = []
userIndex = None

loginAttempts = 0
loggedIn = False

error = ""

# ------------------------ Functions ------------------------
# ~~ Reading CSV files of the users and putting their data in their dedicated list
def readCSVFile(fileName):
    with open(fileName, "r", encoding="utf-8") as f:
        for line in f: 
            username, password = line.strip().split(",")
            users.append((username, password))

# ~~ Finds the row at which the user is present to find their corresponding data
def findUserIndex(array, name):
    for i, row in enumerate(array):
        if row[0] == name:
            return i
    return -1
# ------------------------ Start of the program ------------------------
while loginAttempts < 3: # ~~ Runs the login attempt 3 times
    print(CLEAR + GREEN + "~~ Welcome to Fast Fitness! ~~" + RESET)
    print(error, (3-loginAttempts), "Login Attempts Left")
    print(YELLOW + "------------------------------------------------------" + RESET)
    username = input("To get " + YELLOW + "started" + RESET + ", please start be entering your " + YELLOW + "username" + RED + ".\n>> Username" + RESET + ": ").lower()

    # ~~ Picking which CSV file to open for credentials
    if(username.count("@") != 1):
        error = ("Your username must have exactly " + RED + "one " + RESET + "@ symbol -")
        continue
    else:
        match username[username.find("@")+1:]:
            case "admin":
                readCSVFile("Users\\admins.csv")
            case "finance":
                readCSVFile("Users\\finance managers.csv")
            case "member":
                readCSVFile("Users\\members.csv")
            case "trainer":
                readCSVFile("Users\\trainers.csv")
            case "frontdesk":
                readCSVFile("Users\\front desk staff.csv")
            case default:
                error = ("Please enter a valid username -")
                continue

    # ~~ Password entering & verification
    password = input("Hello, " + BLUE + f"{username[:username.find("@")]}" + RESET + "! To access your account please input your password." + RED +"\n>> Password" + RESET + ": ")

    if(password != users[findUserIndex(users, username)][1]):
        error = (RED + "Incorrect Username / Password! -" + RESET)
        loginAttempts += 1
    else:
        print("Welcome back " + BLUE + f"{username[:username.find("@")]}" + RESET)
        loggedIn = True
        break

# ~~~~ Logging in handling
if(loggedIn == False):
    print(error + " --- OUT OF ATTEMPTS! ---")
    exit()
if(loggedIn == True):
    match username[username.find("@")+1:]:
            case "admin":
                exec(open("admin.py").read())
            case "finance":
                exec(open("admin.py").read())
            case "member":
                exec(open("admin.py").read())
            case "trainer":
                exec(open("admin.py").read())
            case "frontdesk":
                exec(open("admin.py").read())