from selenium import webdriver

driver = webdriver.Chrome()

driver.get(f"file:///../popup.html")

driver.quit()