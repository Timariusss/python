from datetime import datetime

KEYWORDS = {
    "greeting": ["привіт", "вітаю", "добрий день", "доброго ранку"],
    "time": ["годин", "котра", "час"],
    "joke": ["жарт", "анекдот", "смішн", "розсміш"],
    "bye": ["бувай", "до побачення", "до зустрічі"],
}


def clean(user_text):
    text = user_text.lower()
    text = "".join(ch for ch in text if ch.isalnum() or ch == " ")
    return text.strip()


def analyze(user_text):
    text = clean(user_text)
    for topic, words in KEYWORDS.items():
        for word in words:
            if word in text:
                return topic
    return "unknown"


def say_greeting():
    return "Привіт, радий тебе чути. як у тебе спарви?"


def say_time():
    now = datetime.now().strftime("%H:%M")
    return "зараз " + now + ", якщо я нічого не переплутав. Може вже час для перерви."


def tell_joke():
    return "Чому барабанщик не ходить у бібліотеку? бо там тихо."


def say_bye():
    return "бувай, було приємно поговорити. Заходь ще."


def say_unknown():
    return "Чесно кажучи, я не зовсім розумю, що ти маєш на увазі. спробуй сказати інакше."


def respond(topic):
    if topic == "greeting":
        return say_greeting()
    if topic == "time":
        return say_time()
    if topic == "joke":
        return tell_joke()
    if topic == "bye":
        return say_bye()
    return say_unknown()


print("Біт: Привіт, я Біт. напиши щось, а щоб вийти, скажи бувай.")
print()

while True:
    user_text = input("
Ти: ")
    topic = analyze(user_text)
    print("Біт: " + respond(topic))
    print()
    if topic == "bye":
        break
