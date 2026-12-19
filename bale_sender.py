import time
import random
import sys
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


CHAT_URL = "https://web.bale.ai/chat?uid=4382931544"
MESSAGE = "میو"

MIN_DELAY = 281
MAX_DELAY = 296


if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).parent
else:
    BASE_DIR = Path(__file__).resolve().parent


CHROMEDRIVER_PATH = BASE_DIR / "chromedriver.exe"
PROFILE_DIR = BASE_DIR / "bale_profile"


def create_driver():

    options = webdriver.ChromeOptions()

    options.add_argument(f"--user-data-dir={PROFILE_DIR}")
    options.add_argument("--start-maximized")
    options.add_experimental_option("excludeSwitches", ["enable-logging"])

    service = Service(str(CHROMEDRIVER_PATH))

    driver = webdriver.Chrome(service=service, options=options)

    return driver


def find_message_box(driver):

    try:
        box = driver.find_element(By.CSS_SELECTOR, "textarea")
        return box
    except:
        pass

    try:
        box = driver.find_element(By.CSS_SELECTOR, "[contenteditable='true']")
        return box
    except:
        return None


def send_message(driver):

    box = find_message_box(driver)

    if not box:
        return False

    try:
        box.send_keys(MESSAGE)
        box.send_keys(Keys.ENTER)
        return True
    except:
        return False


def internet_ok(driver):

    try:
        driver.execute_script("return navigator.onLine")
        return True
    except:
        return False


def ensure_chat_loaded(driver):

    for _ in range(20):

        if find_message_box(driver):
            return True

        time.sleep(2)

    return False


def bot_loop():

    PROFILE_DIR.mkdir(exist_ok=True)

    driver = None

    while True:

        try:

            print("Starting Chrome...")

            driver = create_driver()

            driver.get("https://web.bale.ai")

            print("Login within 60 seconds...")

            time.sleep(60)

            driver.get(CHAT_URL)

            loaded = ensure_chat_loaded(driver)

            if not loaded:
                print("Chat not loaded")
                driver.quit()
                time.sleep(10)
                continue

            print("Bot running...")

            while True:

                if not internet_ok(driver):
                    print("No internet...")
                    time.sleep(10)
                    continue

                ok = send_message(driver)

                if not ok:
                    print("Message failed, refreshing...")
                    driver.refresh()
                    time.sleep(8)

                delay = random.randint(MIN_DELAY, MAX_DELAY)

                print(f"Next message in {delay} seconds")

                time.sleep(delay)

        except Exception as e:

            print("Error:", e)

            try:
                if driver:
                    driver.quit()
            except:
                pass

            time.sleep(10)


if __name__ == "__main__":

    bot_loop()
