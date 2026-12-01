
from pyscript import document

def candidate_checker(e):
    club_members = [
        "zophia wenceslao",
        "max calata",
        "margo de guzman",
        "lance burgos",
        "bea cruz"
    ]

    f_name = document.getElementById("first-name").value
    l_name = document.getElementById("last-name").value

    candidate = f_name.strip() + " " + l_name.strip()

    member_checker = candidate.lower() in club_members

    messages = (
        f"Sorry {candidate}, your name is not on the list.",
        f"Congratulations {candidate}! You are now part of the Math Club."
    )

    document.getElementById("result").innerHTML = messages[member_checker]
