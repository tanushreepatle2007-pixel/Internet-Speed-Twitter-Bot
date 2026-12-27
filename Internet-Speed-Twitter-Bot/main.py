from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from time import sleep

X_URL = "https://x.com/"

PROMISED_DOWN = 1000
PROMISED_UP = 1000


class InternetSpeedTwitterBot:

    def __init__(self):
        self.driver = webdriver.Chrome()
        self.down = 0
        self.up = 0

    def get_internet_speed(self):

        self.driver.get("https://www.speedtest.net/")

        # Accept cookies if popup appears
        try:
            cookie_button = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable(
                    (By.ID, "onetrust-accept-btn-handler")
                )
            )
            cookie_button.click()
            print("Cookies accepted")

        except TimeoutException:
            print("Cookie popup not displayed")

        # Click GO button
        go_button = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, ".MuiTypography-h1")
            )
        )

        go_button.click()

        print("Speed test started...")

        # Wait for speed test to complete
        sleep(90)

        # Get download and upload speeds

        # Get download and upload speeds
        speed_elements = self.driver.find_elements(
            By.CLASS_NAME, "css-s31qlv"
        )

        self.down = float(speed_elements[1].text)
        self.up = float(speed_elements[3].text)

        print("\n---------- INTERNET SPEED RESULTS ----------")
        print(f"Download Speed: {self.down} Mbps")
        print(f"Upload Speed: {self.up} Mbps")
        print("--------------------------------------------")

    def tweet_at_provider(self):
        tweet = (
            f"My internet speed is slower than promised!\n"
            f"Download: {self.down} Mbps (Promised: {PROMISED_DOWN} Mbps)\n"
            f"Upload: {self.up} Mbps (Promised: {PROMISED_UP} Mbps)"
        )

        print("\nTweet to review:")
        print(tweet)


# Create object
bot = InternetSpeedTwitterBot()
bot.get_internet_speed()
bot.tweet_at_provider()
