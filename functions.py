import json
from pathlib import Path
from selenium import webdriver
CONFIG_PATH = Path(__file__).resolve().parent / "Config" / "settings.json"


def initialize_browser(browser):

    if browser.lower() == "chrome":
        options = webdriver.ChromeOptions()
        options.add_argument("--headless")
        driver = webdriver.Chrome(options=options)

    elif browser.lower() == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--headless")
        driver = webdriver.Firefox(options=options)

    elif browser.lower() == "edge":
        options = webdriver.EdgeOptions()
        options.add_argument("--headless")
        driver = webdriver.Edge(options=options)

    return driver


def switch_browser():

    browsers = {
        "1": "chrome",
        "2": "firefox",
        "3": "edge"
    }

    print("\nChoose your browser:")
    print("[1] Google Chrome")
    print("[2] Firefox")
    print("[3] Microsoft Edge")

    while True:
        choice = input("Browser: ")

        if choice in browsers:
            browser = browsers[choice]
            break

        print("Invalid selection.")

    CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)

    with open(CONFIG_PATH, "w") as file:
        json.dump({"browser": browser}, file, indent=4)

    return browser


def get_browser():

    if CONFIG_PATH.exists():
        with open(CONFIG_PATH, "r") as file:
            settings = json.load(file)

        if settings.get("browser"):
            return settings["browser"]

    return switch_browser()
