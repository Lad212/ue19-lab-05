import requests

URL = "https://v2.jokeapi.dev/joke/Any?safe-mode"


def main():
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    data = response.json()

    if data["type"] == "single":
        print(data["joke"])
    else:
        print(data["setup"])
        print(data["delivery"])


if __name__ == "__main__":
    main()
