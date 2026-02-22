from threading import Thread
from browserstack_config import get_driver
from selenium.webdriver.common.by import By
import time


def run_test(cap):

    driver = get_driver(cap)

    try:
        print("Starting test on:", cap.get("browserName", cap.get("deviceName")))

        driver.get("https://elpais.com/opinion/")

        time.sleep(6)

        # verify Spanish page loaded
        body_text = driver.find_element(By.TAG_NAME, "body").text.lower()

        if "opinión" in body_text or "opinion" in body_text:
            print("Page loaded correctly on:", cap.get("browserName", cap.get("deviceName")))
        else:
            print("Content not detected!")

    finally:
        driver.quit()


# -------- 5 PARALLEL ENVIRONMENTS --------
capabilities_list = [

    # Windows Chrome
    {
        "browserName": "Chrome",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "11",
        "name": "Windows Chrome Test"
    },

    # Windows Firefox
    {
        "browserName": "Firefox",
        "browserVersion": "latest",
        "os": "Windows",
        "osVersion": "10",
        "name": "Windows Firefox Test"
    },

    # Mac Safari
    {
        "browserName": "Safari",
        "browserVersion": "latest",
        "os": "OS X",
        "osVersion": "Monterey",
        "name": "Mac Safari Test"
    },

    # Android Mobile
    {
        "deviceName": "Samsung Galaxy S22",
        "realMobile": "true",
        "osVersion": "12.0",
        "name": "Android Test"
    },

    # iPhone Mobile
    {
        "deviceName": "iPhone 14",
        "realMobile": "true",
        "osVersion": "16",
        "name": "iOS Test"
    }
]


threads = []

for cap in capabilities_list:
    t = Thread(target=run_test, args=(cap,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("ALL 5 PARALLEL TESTS COMPLETED")