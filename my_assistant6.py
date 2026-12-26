import speech_recognition as sr

recognizer = sr.Recognizer()


def listen():
    try:
        with sr.Microphone() as source:
            print("[слухаю...]")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=7)
        text = recognizer.recognize_google(audio, language="uk-UA")
    except sr.WaitTimeoutError:
        print("біт: щось тихо, я ще почекаю")
        text = ""
    except sr.UnknownValueError:
        print("біт: не розібрав, скажи ще раз")
        text = ""
    except sr.RequestError:
        print("біт: здаєтся нема інтернету")
        text = ""
    return text.lower()


print("біт: привіт, я тебе слухаю")

while True:
    text = listen()

    if text == "":
        continue

    print("ти сказав:", text)

    if "стоп" in text:
        print("біт: тримай ритм, бувай")
        break
    elif "музик" in text:
        print("біт: спробуй lo-fi, під домашку саме то")
    elif "мотивуй" in text:
        print("біт: ти вже почав, а це найважче")
    elif "як справи" in text:
        print("біт: та норм, сиджу слухаю тбее. а ти як")
    elif "жарт" in text:
        print("біт: мій код запрацював з першого разу. оце і є жарт")
    else:
        print("біт: я почув", text, "але такого ще не вмію")
