# Global variables
def reset_game():
    global score, bloodlust, power, alliance, ending, player_name
    score = 0
    bloodlust = 0
    power = "None"
    alliance = "None"
    ending = "Unfinished"
    player_name = "" 

# Character Introductions
def intro():
    global player_name
    reset_game()
    print("\n🌑 NIGHTBOUND — A Vampire Choice Game")


    player_name = input("What is your name, nightwalker (your name) ? ").strip()

    print("\n🌑 NIGHTBOUND — Chapter 1: The Awakening")

    print(f"\nWelcome, {player_name}. You awaken in a dark alley. Your throat burns. You remember... nothing.")
    print("A shadow approaches — a woman with glowing violet eyes.")
    print("'You've turned,' she says. 'But not fully. You have a choice.'")
    character_choice()

# Chapter 1: The Awakening
def character_choice():
    global alliance
    print("\nShe offers two paths:")
    print("1. Follow her to the vampire court.")
    print("2. Escape and seek the vampire hunters.")
    choice = input("Choose 1 or 2: ")

    if choice == "1":
        alliance = "vampires"
        print("\nYou follow her into the night. Her name is Selene. You are now bound to the court.")
    elif choice == "2":
        alliance = "hunters"
        print("\nYou flee and are captured by hunters. They sense your struggle and offer a chance at redemption.")
    else:
        print("Choose wisely...")
        character_choice()

    discover_power()

def discover_power():
    global power, score
    print("\nYou feel something awaken in you... a gift.")
    print("1. Speed")
    print("2. Telepathy")
    print("3. Shadow Control")
    choice = input("Choose your power(1/2/3): ")

    if choice == "1":
        power = "Speed"
    elif choice == "2":
        power = "Telepathy"
    elif choice == "3":
        power = "Shadow Control"
    else:
        power = "Instinct"

    score += 10
    first_feeding()

def first_feeding():
    global bloodlust, score
    print("\nYour hunger grows. You find a sleeping human nearby.")
    print("Do you feed or resist?")
    choice = input("FEED / RESIST: ").strip().lower()

    if choice == "feed":
        bloodlust += 1
        score += 5
        print("\nWarm blood fills you. Your senses sharpen.")
    elif choice == "resist":
        print("\nYou turn away, shaking. You keep a part of your humanity.")
        score += 10
    else:
        print("\nYour indecision leaves you weaker.")
        score += 2

    print("\n🏆 Score:", score)
    print("🩸 Bloodlust:", bloodlust)
    next_chapter_prompt()

def next_chapter_prompt():
    choice = input("\nDo you want to continue to Chapter 2? (yes/no): ").strip().lower()
    if choice == "yes":
        chapter_two_intro()
    else:
        print("\nYou walk into the night, story unfinished...")

# Chapter 2: The Edge of Hunger
def chapter_two_intro():
    global score, bloodlust
    print("\n🦇 NIGHTBOUND — Chapter 2: The Edge of Hunger")

    print("Your control is tested. Blood calls to you. So does purpose.")
    print("Selene (or the hunters) offer a trial to prove your loyalty.")

    trial_of_control()

def trial_of_control():
    global score, bloodlust
    print("\nA human is offered — criminal, but still human.")
    print("Do you drain them, bite without killing, or refuse?")
    choice = input("DRAIN / BITE / REFUSE: ").strip().lower()

    if choice == "drain":
        bloodlust += 1
        score += 5
        print("\nThe blood empowers you. But you lose a piece of yourself.")
    elif choice == "bite":
        bloodlust += 1
        score += 10
        print("\nYou taste blood but show restraint. A delicate balance.")
    elif choice == "refuse":
        print("\nYou walk away. The others are surprised by your will.")
        score += 15
    else:
        print("\nYou hesitate. The moment passes.")
        score += 5

    print("\n🏆 Score:", score)
    print("🩸 Bloodlust:", bloodlust)
    next_chapter_3_prompt()

def next_chapter_3_prompt():
    choice = input("\nDo you want to continue to Chapter 3? (yes/no): ").strip().lower()
    if choice == "yes":
        chapter_three_intro()
    else:
        print("\nYou walk away from fate, uncertain of what you truly are...")

# Chapter 3: Bloodlines
def chapter_three_intro():
    global bloodlust, score, alliance, power

    print("\n🌕 NIGHTBOUND — Chapter 3: Bloodlines")

    print("You return to the ancient crypt. A forgotten chamber opens, revealing a mural—your face among ancient vampires.")
    print("'You were turned by someone close to you,' Selene (or the hunter leader) says. 'A betrayal masked as mercy.'")

    print("\nDo you want to know who turned you?")
    choice = input("YES / NO: ").strip().lower()

    if choice == "yes":
        print("\nThe betrayer is revealed — your former lover, Aric. He turned you to save himself from a blood pact, using your soul as currency.")
        print("You remember your human past: a healer, a protector of innocents. The loss burns inside you.")
        score += 20
    else:
        print("\nYou turn away from the truth, clinging to the present. But the past echoes in your blood.")
        score += 5

    print("\nDo you seek vengeance or redemption?")
    path = input("VENGEANCE / REDEMPTION: ").strip().lower()

    if path == "vengeance":
        bloodlust += 2
        score += 10
        print("\nYour fury ignites. You swear to find Aric and end him, no matter the cost.")
    elif path == "redemption":
        bloodlust = max(bloodlust - 1, 0)
        score += 15
        print("\nYou vow to rise above the darkness and protect others from the fate you suffered.")
    else:
        print("\nYou walk the line between wrath and forgiveness.")
        score += 5

    print("\n🏆 Score:", score)
    print("🩸 Bloodlust:", bloodlust)
    next_chapter_4_prompt()

def next_chapter_4_prompt():
    choice = input("\nDo you want to continue to Chapter 4? (yes/no): ").strip().lower()
    if choice == "yes":
        chapter_four()
    else:
        print("\nThe battle wanes... but your story remains untold.")

# Chapter 4: The Rising
def chapter_four():
    global score, bloodlust

    print("\n🌘 NIGHTBOUND — Chapter 4: The Rising")

    print("Word spreads: Aric has returned, wielding forbidden blood magic. He seeks to become the Night Sovereign.")
    print("Selene and the hunters form a fragile alliance, asking you to lead the strike.")

    print("Do you lead the charge, infiltrate Aric's court, or confront him alone?")
    choice = input("LEAD / INFILTRATE / ALONE: ").strip().lower()

    if choice == "lead":
        score += 20
        print("\nYou rally the united forces of vampire and hunter. A brutal war begins, and you're hailed as a general.")
    elif choice == "infiltrate":
        score += 25
        print("\nYou enter Aric's stronghold under disguise, learning his secrets. But you risk losing yourself again.")
    elif choice == "alone":
        score += 15
        bloodlust += 1
        print("\nYou face Aric in solitude. It's reckless, but your power surges with purpose.")
    else:
        print("\nYou falter. The others step forward in your place.")
        score += 5

    print("\n🏆 Score:", score)
    print("🩸 Bloodlust:", bloodlust)
    next_chapter_5_prompt()

def next_chapter_5_prompt():
    choice = input("\nDo you want to continue to Chapter 5? (yes/no): ").strip().lower()
    if choice == "yes":
        chapter_five()
    else:
        print("\nThe battle wanes... but your story remains untold.")

# Chapter 5: The Eclipse
def chapter_five():
    global score, bloodlust, alliance, power, ending, player_name

    print("\n🌑 NIGHTBOUND — Chapter 5: The Eclipse")

    print("The night of prophecy arrives. Aric begins the Eclipse ritual, draining life from the city.")

    print("\nYou confront Aric in the heart of the eclipse. He offers you a place beside him, eternal rule.")
    choice = input("JOIN / FIGHT: ").strip().lower()

    if choice == "join":
        if bloodlust >= 3:
            print("\nYou embrace the dark. Together, you rule as tyrants of the eternal night. But your soul is lost.")
            ending = "Dark Throne"
            score += 10
        else:
            print("\nHe senses your hesitation. Aric turns on you. You fall... but light returns as others stop him.")
            ending = "Martyr"
            score += 5
    elif choice == "fight":
        if alliance == "hunters" and power == "Shadow Control":
            print("\nUsing shadow and light, you shatter Aric's ritual. The hunters strike, ending his reign.")
            ending = "Savior of Light"
            score += 30
        elif alliance == "vampires" and power == "Telepathy":
            print("\nYou invade Aric's mind. Memories and pain flood him. He collapses, defeated by the past.")
            ending = "Mindbreaker"
            score += 25
        else:
            print("\nWith sheer will, you face Aric and land the final blow. He disintegrates under your fury.")
            ending = "Lone Victor"
            score += 20
    else:
        print("\nYou hesitate... Aric escapes, wounded. The war continues another night.")
        ending = "Unfinished War"
        score += 5

    print("\n✨ The story ends. Your final stats:")
    print("🏆 Final Score:", score)
    print("🩸 Final Bloodlust:", bloodlust)
    print("🔮 Power:", power)
    print("🛡️ Alliance:", alliance)
    print("📖 Ending:", ending)
    print(f"\nThank you for playing, {player_name}.")

    again = input("\nWould you like to play again? (yes/no): ").strip().lower()
    if again == "yes":
        intro()
    else:
        print(f"\nFarewell, {player_name}...")

# Start the game
intro()
