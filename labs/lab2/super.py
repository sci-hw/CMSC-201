question = input("Are you a villain, or a hero?\n")

if question == "villain":
    name = input("What is your name?\n")
    print(name + " sounds pretty evil!")

elif question == "hero":
    number_saved = int(input("How many people have you saved?\n"))

    if number_saved <= 10:
        print("Go on more patrols!")

    elif number_saved > 10 and number_saved < 100:
        print("Sounds like you're making a difference!")

    elif number_saved >= 100:
        print("Wow, great job saving the city!")