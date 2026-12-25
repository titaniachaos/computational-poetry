"""A poem for two voices, on a shared terminal."""

opening = (
    "I am happy that you exist.\n"
    "I am happy that we have each other.\n\n"
    "When we fail to understand each other,\n"
    "an abyss opens within me.\n\n"
    "I fear making mistakes.\n"
    "I fear losing you.\n"
    "I fear being alone."
)


def intention():
    return (
        "I want us to understand each other better.\n"
        "I want to understand you.\n"
        "I want to be understood.\n\n"
        "I want to make room for your vulnerability.\n"
        "I want there to be room for mine.\n\n"
        "I want us to trust that our relationship\n"
        "can survive our mistakes.\n\n"
        "I want there to be room for you.\n"
        "I want there to be room for me.\n"
        "I want neither of us to disappear\n"
        "for there to be an us.\n\n"
        "I want to love you\n"
        "with trust,\n"
        "with freedom,\n"
        "with compassion."
    )


def listen(heard):
    words = yield
    while True:
        heard.append(words)
        words = yield "Acknowledged. Not necessarily understood."


def pause():
    print("\nA pause has been requested.")
    print("We can resume when we both wish to.")
    for person in ("me", "you"):
        while True:
            choice = input(f"{person} — /resume or /end: ")
            if choice == "/end":
                return False
            if choice == "/resume":
                break
    return True


def encounter(me, you):
    listeners = {"me": me, "you": you}
    pending = {"me": None, "you": opening}
    silence_chosen_by = None
    person, other = "you", "me"

    print(opening)
    print("\nHow is it for you?")
    print("\n/heard: acknowledge the other's latest words")
    print("/silence: choose silence")
    print("/pause: ask for a pause")
    print("/end: leave the conversation")
    print("Or speak freely. An empty line leaves its meaning open.")

    while True:
        words = input(f"\n{person} > ")

        if words == "/end":
            break

        if words == "/heard":
            if pending[person] is not None:
                print(listeners[person].send(pending[person]))
                pending[person] = None
                silence_chosen_by = None
            else:
                print("There are no new words to acknowledge.")
            continue

        if words == "/pause":
            silence_chosen_by = None
            print("\n" + intention())
            if not pause():
                break

        elif words == "/silence":
            if silence_chosen_by == other:
                print("We have both chosen silence.")
                silence_chosen_by = None
            else:
                print("One of us has chosen silence.")
                silence_chosen_by = person
            print("\n" + intention())

        elif words == "":
            meaning_of_silence = None
            silence_chosen_by = None
            if meaning_of_silence is None:
                print("I do not know what this silence means.")
            print("\n" + intention())

        else:
            pending[other] = words
            silence_chosen_by = None

        person, other = other, person


if __name__ == "__main__":
    heard_by_me = []
    heard_by_you = []

    me = listen(heard_by_me)
    you = listen(heard_by_you)
    next(me)
    next(you)

    try:
        encounter(me, you)
    except (EOFError, KeyboardInterrupt):
        print("\nThe conversation has stopped.")
    finally:
        me.close()
        you.close()
        print("\n" + intention())
