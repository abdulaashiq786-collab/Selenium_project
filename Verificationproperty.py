from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
o.add_experimental_option("detach",True)
driver=Chrome(options=o)
driver.get("https://www.netflix.com/in/")
driver.maximize_window()
sleep(2)
print(driver.title)
sleep(2)
print(driver.current_url)
sleep(2)
print(driver.page_source)
driver.close()