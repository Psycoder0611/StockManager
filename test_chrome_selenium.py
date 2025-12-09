from selenium import webdriver
from selenium.webdriver.chrome.service import Service

# path to chromedriver installed via brew
driver_path = "/opt/homebrew/bin/chromedriver"


chrome_path = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

options = webdriver.ChromeOptions()
options.binary_location = chrome_path
options.add_experimental_option("detach", True)  # keep browser open

service = Service(driver_path)
driver = webdriver.Chrome(service=service, options=options)

driver.get("https://www.google.com")
