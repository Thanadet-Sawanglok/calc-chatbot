import re
import math

responses = {
    "hi": "Hello!",
    "hello": "Hi there!",
    "hey" : "Hello!",
    "how are you?": "I'm doing well, thank you!",
    "calculate": "I can calculate about these things +,-,*,/,^,sqrt(),sin(),cos(),tan()",
    "default": "I'm sorry, I didn't understand that.",
}

def word_tokenize(user_input):
    text = user_input.lower().strip()
    tokens = re.findall(r"\b\w+\b|\?|[+]", text)
    return tokens

def funcmath(text):
    return bool(re.fullmatch(r"[0-9+\-*/().\s^sqrtsincostan]+", text))

def funcpower(expr):
    return expr.replace("^", "**")

def funcexpo(expr):
    return re.sub(r"sqrt\(([^)]+)\)", r"math.sqrt(\1)", expr)

def funcsin(expr):
    return re.sub(r"sin\(([^)]+)\)", r"math.sin(math.radians(\1))", expr)

def funccos(expr):
    return re.sub(r"cos\(([^)]+)\)", r"math.cos(math.radians(\1))", expr)

def functan(expr):
    return re.sub(r"tan\(([^)]+)\)", r"math.tan(math.radians(\1))", expr)

def safe_eval(expr):
    expr = expr.lower().strip()
    expr = funcpower(expr)
    expr = funcexpo(expr)
    expr = funcsin(expr)
    expr = funccos(expr)
    expr = functan(expr)
    try:
        result = eval(expr, {"__builtins__": None}, {"math": math})
        return result
    except Exception:
        return None

def respond(user_input):
    text = user_input.lower().strip()
    if funcmath(text):
        result = safe_eval(text)
        if result is not None:
            result = round(result, 6)
            return f"The answer is {result}"

    if text in responses:
        return responses[text]

    else :
        tokens = word_tokenize(text)

    for token in tokens:
        if token in responses:
            return responses[token]

    return responses["default"]


def main():
    print("Chatbot: Hello! How can I help you?")
    while True:
        user_input = input("You: ")
        if user_input.lower() == 'exit':
            print("Chatbot: Goodbye!")
            break
        response = respond(user_input)
        print("Chatbot:", response)

if __name__ == "__main__":
    main()