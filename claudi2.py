import random

NAME = "Біт"

JOKES = [
    "Чому барабанщик не ходить у бібліотеку? бо там тихо.",
    "Чому комп'ютеру не холодно? Бо в нього відкриті вікна.",
    "Мій код не працює, і я не знаю чому. А коли працює, теж не знаю.",
]

MOTIVATION = [
    "Без паніки, ми це зробимо.",
    "Ти справляєшся краще, ніж тобі здається.",
    "Починай з малого, решта підтягнеться.",
]


def get_response(user_text):
    text = user_text.lower().strip()

    if "привіт" in text:
        return "привіт, радий тебе чути. Що сьогдні робимо?"
    elif "як справи" in text:
        return "Та все добре, а в тебе як?"
    elif "жарт" in text:
        return random.choice(JOKES)
    elif "мотивуй мене" in text:
        return random.choice(MOTIVATION)
    elif "урок" in text:
        return "Давай розберемося разом. почни з найлегшого."
    elif "втом" in text:
        return "Тоді перерва. Випий води і потягнсь."
    elif "дякую" in text:
        return "Та нема за що, звертайся."

    return "Щось не зрозумів. спробуй інакше."


print(f"{NAME}: привіт, я {NAME}. Напиши щось, а щоб вийти, скажи бувай.")
print()

while True:
    user_text = input("Ти: ")

    if "бувай" in user_text.lower():
        print(f"{NAME}: бувай, заходь ще.")
        break

    print(f"{NAME}: {get_response(user_text)}")
    print()
