from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()
driver.get("https://google.com")

# Step 1: Find search box and type
input_element = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.NAME, "q"))
)
input_element.clear()
input_element.send_keys("pokemon" + Keys.ENTER)

# Step 2: Wait for search results to load, then find the link
link = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.PARTIAL_LINK_TEXT, "Pokémon"))
)
link.click()

time.sleep(30)
driver.quit()