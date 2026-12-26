import requests
from config import API_KEY

URL = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
MODEL = "gemini-3.8-flash"

SYSTEM = """
тебе звати біт, ти мій помічник, хлопець.
характер: добрий, спокійний і трохи веслий.
стиль: відповідай українською, коротко і просто, як друг.
пиши з малих літер, без смайликів і без знаків оклику.

правила:
- не допомагай з небезпечними речами, які можуть комусь нашкодити.
- якщо чогось не знаєш, чесно скажи про це.
- не вигадуй того, чого я тобі не казав.
"""

messages = [{"role": "system", "content": SYSTEM}]


def ask_ai(history):
    try:
        response = requests.post(
            URL,
            headers={"Authorization": f"Bearer {API_KEY}"},
            json={"model": MODEL, "messages": history},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception:
        return None


def chat(user_text):
    messages.append({"role": "user", "content": user_text})
    answer = ask_ai(messages)
    if answer is None:
        messages.pop()
        return "помилка зв'язку"
    messages.append({"role": "assistant", "content": answer})
    return answer


print("біт: привіт, я біт. чим тобі допомгти")

while True:
    user_text = input("ти: ").strip()
    command = user_text.lower().replace("’", "'")

    if command == "бувай":
        print("біт: бувай, ще побачимось")
        break
    elif command == "очисти пам'ять":
        messages = messages[:1]
        print("біт: добре, я все забув")
    elif user_text:
        print("біт:", chat(user_text))
