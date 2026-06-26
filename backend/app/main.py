from app.aura import Aura


def main():

    aura = Aura()

    while True:

        print("\n==============================")
        print("AURA v0.1")
        print("==============================")

        user = input("You: ")

        if user.lower() == "exit":
            break

        aura.process(user)


if __name__ == "__main__":
    main()