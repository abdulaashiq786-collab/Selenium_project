#write a script launch empty chrome
"""
from selenium.webdriver import Chrome
c=Chrome()
"""
#write a script to launch empty firefox browser
"""
from selenium.webdriver import Firefox
f=Firefox()
"""
#ws to launch empty edge browser

"""from selenium.webdriver import Edge
e=Edge()
"""
#to withstand the longer duration we should follow the below code

"""from selenium.webdriver import Chrome,ChromeOptions
o=ChromeOptions()
o.add_experimental_option('detach',True)

#write a  script to Enter the URL

#example on secured url
""driver =Chrome(options=o)
driver.get("https://www.amazon.in/")
"""
#example on non secured url

"""driver=Chrome(options=o)
driver.get("http://www.facebook.com/")
"""
##example on invalid url

"""driver=Chrome(options=o)
driver.get("www.fb.com")
"""
##example on close()
"""driver=Chrome(options=o)
driver.get("http://localhost/login.do")
sleep(4)
driver.close()
"""
##example on quit()

"""from time import sleep
driver=Chrome(options=o)
driver.get("https://www.facebook.com/")
sleep(5)
driver.quit()
"""
#
#WS  to maximize the chrome browser

"""from time import sleep
driver=Chrome(options=o)
driver.get("http://www.amazon.com/")
sleep(2)
driver.maximize_window()
sleep(2)
driver.minimize_window()
sleep(2)
driver.maximize_window()
sleep(2)
driver.fullscreen_window()
sleep(2)
driver.quit()
"""

