from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
driver=Chrome(options=o)
driver.maximize_window()
sleep(2)
driver.get("https://www.irctc.co.in/nget/train-search")
driver.maximize_window()
sleep(2)
driver.find_element(By.CLASS_NAME, 'btn.btn-primary').click()
driver.find_element(By.ID,'adg_close_btn').click()

"""driver.find_element(By.CSS_SELECTOR, "a[aria-label='Click here to Login in application']").click()
sleep(2)
driver.find_element(By.CSS_SELECTOR, "a[aria-label='Click here to register your account with IRCTC']").click()
sleep(3)
driver.find_element(By.CSS_SELECTOR, "#userName").send_keys("Nasir")
driver.find_element(By.CSS_SELECTOR, "#usrPwd").send_keys("Nasir@1234")
driver.find_element(By.CSS_SELECTOR, "#cnfUsrPwd").send_keys("Nasir@1234")"""
#example for css selector
driver.get("https://www.irctc.co.in/nget/train-search")
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR,"button[type='submit']").click()
driver.find_element(By.CLASS_NAME,'h_menu_drop_button.hidden-xs').click()
driver.find_element(By.CLASS_NAME,'search_btn').click()
driver.find_element(By.CSS_SELECTOR,"label[class=search_btn']").click()
driver.find_element(By.CLASS_NAME,"search_btn").click()


