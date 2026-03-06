from pyscript import document
from js import window

def create_account():

    username = document.getElementById("username").value
    password = document.getElementById("password").value

    result = document.getElementById("output")

    if len(username) < 7:
        result.innerText = "Username must be at least 7 characters."

    elif len(password) < 10:
        result.innerText = "Password must be at least 10 characters."

    elif not any(c.isalpha() for c in password):
        result.innerText = "Password must contain at least one letter."

    elif not any(c.isdigit() for c in password):
        result.innerText = "Password must contain at least one number."

    else:
        result.innerText = "Account created successfully!"

def check():

    reg = document.getElementById("reg").value
    med = document.getElementById("med").value
    grade = int(document.getElementById("grade").value)

    result = document.getElementById("output")

    if reg == "no":
        result.innerText = "You need to register online first."

    elif med == "no":
        result.innerText = "You need to secure medical clearance."

    else:

        if grade == 7:
            team = "Blue Bears"
        elif grade == 8:
            team = "Red Bulldogs"
        elif grade == 9:
            team = "Yellow Tigers"
        else:
            team = "Green Hornets"

        result.innerText = "Congrats! You are eligible. Your team is: " + team

def show_players():

    players = [
    "Bunag",
    "Ponio",
    "Pangilinan",
    "Ayson",
    "Galang",
    "Capati",
    "Crisostomo",
    "Muyrong",
    "Basillio S.",
    "Castro"
    ]

    player_list = document.getElementById("players")

    player_list.innerHTML = ""

    for i in range(len(players)):
        player_list.innerHTML += "<li>" + players[i] + "</li>"

window.create_account = create_account
window.check = check
window.show_players = show_players