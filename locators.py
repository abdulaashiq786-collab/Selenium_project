###locators
"""from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
from selenium.webdriver.common.by import By
o=ChromeOptions()
o.add_experimental_option('detach',True)
driver=Chrome(options=o)
driver.get("file:///C:/Users/Admin/Desktop/loginpage.html")
driver.maximize_window()
sleep(2)
un=driver.find_element(By.ID,"a1")
un.send_keys("abdul.aashiq786@gmail.com")
"""
"""from selenium.webdriver import Chrome,ChromeOptions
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
"""
#1.id
#way1:finding the element address & storing in a variable
"""from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
from selenium.webdriver.common.by import By
o=ChromeOptions()
o.add_experimental_option('detach',True)
driver=Chrome(options=o)
driver.get("file:///C:/Users/Admin/Desktop/loginpage.html")
driver.maximize_window()
sleep(2)
un=driver.find_element(By.ID,"a1")
un.send_keys("abdul.aashiq786@gmail.com")
"""

#way2:Finding the element & performing action on same line

from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
from selenium.webdriver.common.by import By
o=ChromeOptions()
o.add_experimental_option('detach',True)
driver=Chrome(options=o)
driver.maximize_window()
"""driver.get("file:///C:/Users/Admin/Desktop/loginpage.html")
driver.maximize_window()
sleep(2)
"""
"""driver.find_element(By.ID,"a1").send_keys("Abdul@889281")
"""
#possibility2:if locator value matches with multiple elements then find_element()
               #will return 1st element address
"""driver=Chrome(options=o)
driver.get("file:///C:/Users/Admin/Desktop/loginpage.html")
driver.maximize_window()
"""
#<different element:a2>
"""pwd=driver.find_element(By.ID,"a2")
pwd.send_keys("selenium@123")
"""
#possibility3:If the locator value not matches with any element then findelement() will throw
              #NoSuchelementexception

"""pwd=driver.find_element(By.ID,"a10")
"""
#NoSuchElementException: Message: no such element: Unable to locate element

#ws to login to facebook
"""driver.get("https://www.facebook.com/")
driver.maximize_window()
sleep(2)
driver.find_element(By.ID,"email").send_keys("abdul.aashiq786@gmail.com")
driver.find_element(By.ID,"pass").send_keys("Abdul@889281")
driver.find_element(By.NAME,"login").click()
"""
#2.name locator

#ws to search a song in youtube.com

"""driver.get("https://youtube.com/")
driver.maximize_window()
driver.find_element(By.NAME,"search_query").send_keys("selenium projects")
driver.find_element(By.CLASS_NAME,"ytSearchboxComponentSearchButton").click()
"""

"""#3.class name
#ws to book a ticket in bookymyshow application
driver.get("https://in.bookmyshow.com/explore/home/bengaluru")
driver.maximize_window()
driver.find_element(By.CLASS_NAME,"sc-1or3vea-15.bMjnfo").click()
sleep(2)
driver.find_element(By.CLASS_NAME,"sc-vuznvr-5.extnng").send_keys("lokah")
sleep(2)
driver.find_element(By.CLASS_NAME,"sc-f42fb7-0.NuxLD").click()
sleep(2)
driver.find_element(By.CLASS_NAME,"sc-1vmod7e-2.ixpVNC").click()
sleep(2)
driver.find_element(By.CLASS_NAME,"sc-vhz3gb-3.dkAzgv").click()

"""

#demowebshop account registration and login(assignment)
"""driver.get("https://demowebshop.tricentis.com")
driver.maximize_window()
sleep(2)
driver.find_element(By.CLASS_NAME,"ico-register").click()
driver.find_element(By.ID,"gender-male").click()
driver.find_element(By.ID,"FirstName").send_keys("Abdul")
driver.find_element(By.ID,"LastName").send_keys("Nasir C A")
driver.find_element(By.ID,"Email").send_keys("abdul.aashiq786@gmail.com")
driver.find_element(By.ID,"Password").send_keys("Abdul@889281")
driver.find_element(By.ID,"ConfirmPassword").send_keys("Abdul@889281")
driver.find_element(By.ID,"register-button").click()
driver.find_element(By.CLASS_NAME,"button-1.register-continue-button").click()"""
"""driver.find_element(By.CLASS_NAME,"ico-login").click()
driver.find_element(By.NAME,"Email").send_keys("abdul.aashiq786@gmail.com")
driver.find_element(By.CLASS_NAME,"password").send_keys("Abdul@889281")
driver.find_element(By.CLASS_NAME,"button-1.login-button").click()"""
"""driver=Chrome(options=o)
driver.get("file:///C:/Users/Admin/Desktop/loginpage.html")
driver.maximize_window()
driver.find_element(By.TAG_NAME,'a').click()"""

"""#5.Link text
#ws to click on facebook link is demo webpage
 driver=Chrome(options=o)
 driver.get("https://www.facebook.com/")
 driver.maximize_window()
 driver.find_element(By.LINK_TEXT,'facebook').click()
"""
""" #example on text with different tag
driver=Chrome(options=o)
driver.get("https://www.ixigo.com/?utm_source=Brand_Ggl_Search&utm_medium=paid_search_google&utm_campaign=Ixigo_Brand&utm_source=brand_g&utm_medium=paid_search_google&utm_campaign=ixigo_brand&gad_source=1&gad_campaignid=773471927&gbraid=0AAAAAC5edWDsMrASm9IBxGYBplw-gGyez&gclid=Cj0KCQjwsPzHBhDCARIsALlWNG3Qk3823nT54UyY6VAzLc2Z1xOyPD_wki2U-PVd4nY4DuyUa7zPciYaAj11EALw_wcB")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,'Search').click()
 #o/p- NoSuchElementException"""

"""#ws to signin to linkedin
driver.get("https://in.linkedin.com/")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,'Join now').click()
driver.find_element(By.ID,'email-or-phone').send_keys("abdul.aashiq786@gmail.com")
driver.find_element(By.ID,'password').send_keys("Abdul@889281")
driver.find_element(By.ID,'join-form-submit').click()
"""

"""#partial link text
#ws to click on ambrane charger product in amazon
driver.get("https://www.amazon.in/")
driver.find_element(By.CLASS_NAME,'a-button-text').click()
driver.find_element(By.ID,'twotabsearchtextbox').send_keys("Ambrane 25W")
driver.find_element(By.ID,'nav-search-submit-button').click()
driver.find_element(By.PARTIAL_LINK_TEXT,'Ambrane 25W').click()
"""


#7.CSS selector
#ws to login for instagram.com
"""driver.get("https://www.instagram.com/")
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR,"input[name='username']").send_keys("instagram")
driver.find_element(By.CSS_SELECTOR,"input[name='password']").send_keys("instagram@123")
driver.find_element(By.CSS_SELECTOR,"BUTTON[type='submit']").click()"""


