import random

prompts = [
    "@Grok, wtf we doing?",
    "Setting up a teams meeting...",
    "Prompting Gemini",
]

def ask_runs():
    return int(input("How many?"))

def main():
    num_of_runs = ask_runs()
    for run in range(num_of_runs):
      print(random.choice(prompts))


if __name__ == "__main__":
    main()