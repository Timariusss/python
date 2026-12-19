import json
import os

USER_FILE = "user.json"
NOTES_FILE = "notes.txt"


def load_user():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return None


def save_user(user):
    with open(USER_FILE, "w", encoding="utf-8") as f:
        json.dump(user, f, ensure_ascii=False, indent=2)


def add_note(text):
    with open(NOTES_FILE, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def read_notes():
    if not os.path.exists(NOTES_FILE):
        return []
    with open(NOTES_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines]


user = load_user()

if user is None:
    print("Біт: привіт, я Біт. а тебе як звати")
    name = input("Ти: ").strip()
    if name == "":
        name = "друже"
    user = {"name": name, "meetings": 1}
    print(f"Біт: радий знайомству, {name}")
else:
    user["meetings"] += 1
    print(f"Біт: йо, {user['name']}. це наша зустріч номер {user['meetings']}")

save_user(user)

while True:
    text = input("Ти: ")
    low = text.lower()

    if low == "бувай":
        print("Біт: бувай, до зустрічі")
        break
    elif low.startswith("запиши"):
        note = text[6:].strip()
        if note == "":
            print("Біт: а що саме записати")
        else:
            add_note(note)
            print("Біт: записав")
    elif "прочитай" in low and "нотатки" in low:
        notes = read_notes()
        if len(notes) == 0:
            print("Біт: нотаток поки немає")
        else:
            print("Біт: твої нотатки:")
            for i, line in enumerate(notes, 1):
                print(f"   {i}. {line}")
    else:
        print("Біт: не зрозумів, спробуй інакше")
