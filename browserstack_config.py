from selenium import webdriver
from selenium.webdriver.chrome.options import Options

USERNAME = "kaushikpal_7m8XFE"
ACCESS_KEY = "19hnsTPynzvqeLf4ZADr"

def get_driver(cap):

    options = Options()

    # Base BrowserStack info
    bstack_options = {
        "userName": USERNAME,
        "accessKey": ACCESS_KEY,
        "sessionName": cap.get("name", "ElPais Test"),
        "buildName": "ElPais Automation Assignment",
        "source": "selenium-python"
    }

    # ---------- DESKTOP ----------
    if "browserName" in cap:

        options.set_capability("browserName", cap["browserName"])
        options.set_capability("browserVersion", cap.get("browserVersion", "latest"))

        bstack_options["os"] = cap["os"]
        bstack_options["osVersion"] = cap["osVersion"]

    # ---------- MOBILE ----------
    elif "deviceName" in cap:

        bstack_options["deviceName"] = cap["deviceName"]
        bstack_options["realMobile"] = "true"
        bstack_options["osVersion"] = cap["osVersion"]

    # Attach BrowserStack options
    options.set_capability("bstack:options", bstack_options)

    driver = webdriver.Remote(
        command_executor="https://hub.browserstack.com/wd/hub",
        options=options
    )

    return driver