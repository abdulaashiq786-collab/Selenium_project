#passportindia registration page
from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
driver=Chrome(options=o)
driver.maximize_window()
sleep(2)
"""driver.get("https://portal2.passportindia.gov.in/AppOnlineProject/user/RegistrationBaseAction?request_locale=en")
driver.find_element(By.ID,'cpvLocationPO').click()
driver.find_element(By.CLASS_NAME,'txtbox').send_keys("Abdul Nasir")
driver.find_element(By.NAME,'surname').send_keys("Chitacool Ashraf")
driver.find_element(By.NAME,'email').send_keys("nasirchitacooltesting313@gmail.com")
driver.find_element(By.NAME,'loginId').send_keys("Nasir@313")
driver.find_element(By.ID,'pwd').send_keys("Abdul@889281")
driver.find_element(By.ID,'confirmPwd').send_keys("Abdul@889281")
driver.find_element(By.ID,'hintAns').send_keys("Null")
driver.find_element(By.CLASS_NAME,'bt').click()"""
