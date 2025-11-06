from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
from selenium.webdriver.common.by import By
o=ChromeOptions()
o.add_experimental_option('detach',True)
driver=Chrome(options=o)
driver.maximize_window()

#8.Xpath
#example on relative path
"""driver.get("file:///C:/Users/Admin/Desktop/xpath.html")
driver.maximize_window()
driver.find_element(By.XPATH,"//div[1]//input[1]").send_keys("A")
driver.find_element(By.XPATH,"//div[1]//input[2]").send_keys("B")
driver.find_element(By.XPATH,"//div[2]//input[1]").send_keys("C")
driver.find_element(By.XPATH,"//div[2]//input[2]").send_keys("D")
"""

#8.1 Xpath by attribute
#8.2 Xpath by text
#8.3 Xpath by groupby index

""""#xpath by attribute-assignment
driver.get("https://www.airtel.in/")
driver.find_element(By.XPATH, "//img[@alt='airtel logo']")
driver.find_element(By.XPATH, "//a[@href='/prepaid']")
driver.find_element(By.XPATH, "//a[@href='/postpaid']")
driver.find_element(By.XPATH, "//a[@href='/broadband']")
driver.find_element(By.XPATH, "//a[@href='/dth']")
driver.find_element(By.XPATH, "//a[@href='/bank']")
driver.find_element(By.XPATH, "//a[@aria-label='open navigation menu']")
driver.find_element(By.XPATH, "//input[@id='searchInput']")
driver.find_element(By.XPATH, "//button[@type='submit']")
driver.find_element(By.XPATH, "//div[@class='hero-banner']")
driver.find_element(By.XPATH, "//span[@class='offer-title']")
driver.find_element(By.XPATH, "//p[@class='footer-text']")
driver.find_element(By.XPATH, "//section[@id='main-banner']")
driver.find_element(By.XPATH, "//div[@role='navigation']")
driver.find_element(By.XPATH, "//img[@loading='lazy']")
driver.find_element(By.XPATH, "//a[@target='_blank']")
driver.find_element(By.XPATH, "//div[@data-testid='plan-card']")
driver.find_element(By.XPATH, "//input[@name='mobileNumber']")
driver.find_element(By.XPATH, "//button[@id='getDetails']")
driver.find_element(By.XPATH, "//label[@for='terms']")

#xpath by groupby index
driver.find_element(By.XPATH, "(//a[@role='button'])[1]")
driver.find_element(By.XPATH, "(//a[@role='button'])[2]")
driver.find_element(By.XPATH, "(//a[@role='button'])[3]")
driver.find_element(By.XPATH, "(//a[@role='button'])[4]")
driver.find_element(By.XPATH, "(//a[@role='button'])[5]")
driver.find_element(By.XPATH, "(//a[@role='button'])[6]")
driver.find_element(By.XPATH, "(//a[@role='button'])[7]")
driver.find_element(By.XPATH, "(//a[@role='button'])[8]")
driver.find_element(By.XPATH, "(//a[@role='button'])[9]")
driver.find_element(By.XPATH, "(//a[@role='button'])[10]")
driver.find_element(By.XPATH, "(//div[@class='plan-card'])[1]")
driver.find_element(By.XPATH, "(//div[@class='plan-card'])[2]")
driver.find_element(By.XPATH, "(//div[@class='plan-card'])[3]")
driver.find_element(By.XPATH, "(//div[@class='plan-card'])[4]")
driver.find_element(By.XPATH, "(//div[@class='plan-card'])[5]")
driver.find_element(By.XPATH, "(//input[@type='text'])[1]")
driver.find_element(By.XPATH, "(//input[@type='text'])[2]")
driver.find_element(By.XPATH, "(//button[@type='button'])[1]")
driver.find_element(By.XPATH, "(//button[@type='button'])[2]")
driver.find_element(By.XPATH, "(//button[@type='button'])[3]")

#xpath by text
driver.find_element(By.XPATH, "//a[text()='Prepaid']")
driver.find_element(By.XPATH, "//a[text()='Postpaid']")
driver.find_element(By.XPATH, "//a[text()='Broadband']")
driver.find_element(By.XPATH, "//a[text()='DTH']")
driver.find_element(By.XPATH, "//a[text()='Bank']")
driver.find_element(By.XPATH, "//a[text()='Airtel Black']")
driver.find_element(By.XPATH, "//a[text()='Wynk Music']")
driver.find_element(By.XPATH, "//a[text()='Xstream Play']")
driver.find_element(By.XPATH, "//a[text()='Business']")
driver.find_element(By.XPATH, "//a[text()='Thanks App']")
driver.find_element(By.XPATH, "//button[text()='Recharge']")
driver.find_element(By.XPATH, "//button[text()='Pay Bill']")
driver.find_element(By.XPATH, "//h2[text()='Best Prepaid Plans']")
driver.find_element(By.XPATH, "//h2[text()='Unlimited 5G Data']")
driver.find_element(By.XPATH, "//p[text()='Enjoy seamless connectivity']")
driver.find_element(By.XPATH, "//h3[text()='Choose the best for you']")
driver.find_element(By.XPATH, "//span[text()='Know More']")
driver.find_element(By.XPATH, "//span[text()='Explore Plans']")
driver.find_element(By.XPATH, "//a[text()='Contact Us']")
driver.find_element(By.XPATH, "//a[text()='Terms & Conditions']")"""


