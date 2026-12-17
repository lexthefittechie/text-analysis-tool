# Welcome user to the text analysis tool
def welcomeuser():
    print("\nWelcome to the text analysis tool, i will mine and analyze a body of text from a file you give me!")

# Get username
def getusername():
    # Print message prompting user to input their name

    # Get input from user into terminal
    usernamefrominput = input("\nTo begin, please enter your username:\n")
    return usernamefrominput

# Greet the user
def greetuser(name):
    print("Hello, " + name)

welcomeuser()

username = getusername()   

greetuser(username) 
