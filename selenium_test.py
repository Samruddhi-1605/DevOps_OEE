from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def run_test():

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    try:
        driver.get("https://www.google.com")

        time.sleep(3)

        title = driver.title

        print("Website Title:", title)

        if "Example" in title:
            print("Website is working properly")
            return True

        else:
            print("Website failed")
            return False

    except Exception as e:
        print("Error:", e)
        return False

    finally:
        driver.quit()


if __name__ == "__main__":
    run_test()