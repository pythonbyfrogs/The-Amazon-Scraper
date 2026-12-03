from functions import get_browser, switch_browser, initialize_browser
from Scraping import Amazon_Scraper
from pathlib import Path
from datetime import datetime
import pandas as pd

# Browser configuration
browser = get_browser()

# Start
GREEN = "\033[38;2;80;200;120m"
RED = "\033[38;2;255;80;80m"
YELLOW = "\033[38;2;255;200;70m"
BLUE = "\033[38;2;80;160;255m"
RESET = "\033[0m"

print(f"{BLUE}\n == The Amazon Scraper =={RESET}")
print("\nYour WebBrowser:")
print(browser)

# Options
def Start():

    global browser
    while True:

        print(f"{GREEN}\nHello, welcome to {BLUE}The Amazon Scraper{RESET}")
        print("\n[1] Start")
        print("[2] Switch Browser")
        print("[3] Exit")

        try:
            option = int(input(f"Select your {RED}Option{RESET}: "))

        except ValueError:
            print("\nPlease enter a number.")
            continue

        # op 1
        if option == 1:
            print("\nStarting scraper...")
            print("\nChoose Amazon marketplace:")
            print("[1] Brazil")
            print("[2] United States")

            marketplace = input(f"Your {RED}choice{RESET}: ").strip()

            search = input("\nEnter your search: ")

            if marketplace == "1":
                amazon_url = "https://www.amazon.com.br"
            elif marketplace == "2":
                amazon_url = "https://www.amazon.com"
            else:
                print("Invalid marketplace.")
                return

            Product_names, Product_prices = Amazon_Scraper.scraping(browser, search, amazon_url)

            # Saving in "Dataframes" folder
            BASE_DIR = Path(__file__).resolve().parent
            data_folder = BASE_DIR / "Dataframes"
            data_folder.mkdir(exist_ok=True)
            date = datetime.now().strftime("%Y-%m-%d")

            dataframe = pd.DataFrame({
                "Product": Product_names,
                "Price": Product_prices
            })

            print("\nChoose the export format:")
            print("1 - CSV")
            print("2 - Excel (.xlsx)")
            choice = input("Your choice (1/2): ").strip()

            if choice == "1":
                dataframe.to_csv(
                    data_folder / f"{search}_{date}.csv",
                    index=False,
                    sep=";",
                    encoding="utf-8-sig"
                )
                print(f"{search}_{date}.csv")

            elif choice == "2":
                dataframe.to_excel(
                    data_folder / f"{search}_{date}.xlsx",
                    index=False
                )
                print(f"{search}_{date}.xlsx")

            else:
                print("\nInvalid option. No file was exported.")

        # op 2
        elif option == 2:
            browser = switch_browser()
            print(f"\n{RED}Browser{RESET} changed to: {browser}")

        # op 3
        elif option == 3:
            print(f"\n{BLUE}Closing Amazon Scraper...{RESET}")
            break

        else:
            print("\nInvalid option")

Start()