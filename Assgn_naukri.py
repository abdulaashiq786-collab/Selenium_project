#launch naukri and enter all the details & register
from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
driver=Chrome(options=o)
driver.maximize_window()
sleep(2)
"""
driver.get("https://www.naukri.com/")
driver.find_element(By.CSS_SELECTOR,'a[title="Jobseeker Register"]').click()
driver.find_element(By.CSS_SELECTOR,'input[id="name"]').send_keys("Nasir Chitacool")
driver.find_element(By.CSS_SELECTOR,'input[name="email"]').send_keys("nasirchitacoolesting313@gmail.com")
driver.find_element(By.CSS_SELECTOR,'input[type="password"]').send_keys("Abdul@889281")
driver.find_element(By.CSS_SELECTOR,'input[maxlength="10"]').send_keys("8892815504")
driver.find_element(By.CSS_SELECTOR,'div[data-val="fresher"]').click()
driver.find_element(By.CSS_SELECTOR,'a[class="checkbox-wrap   "]').click()
driver.find_element(By.CSS_SELECTOR,'input[type="submit"]').click()
driver.find_element(By.CSS_SELECTOR,'a[href="https://login.naukri.com/nLogin/Login.php"]').click()
driver.find_element(By.CLASS_NAME,'err-border').send_keys("nasirchitacooltesting313@gmail.com")
driver.find_element(By.CSS_SELECTOR,'input[type="password"]').send_keys("Abdul@889281")
driver.find_element(By.LINK_TEXT,'Login').click()"""
