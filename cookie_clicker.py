from time import sleep
from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options=webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)

driver=webdriver.Chrome(options=chrome_options)

driver.get("https://ozh.github.io/cookieclicker/")

sleep(3)

lang = driver.find_element(By.ID, "langSelect-EN")
lang.click()

sleep(2)

cookie=driver.find_element(By.XPATH, '//*[@id="bigCookie"]')
for i in range(100):
    cookie.click()