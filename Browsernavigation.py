#ws to perform forward,backward & refresh action on the browser
"""from selenium.webdriver import Chrome,ChromeOptions
from time import sleep
o=ChromeOptions()
driver=Chrome(options=o)
driver.maximize_window()
sleep(2)
driver.get("https://www.netflix.com/in/")
sleep(2)
driver.back()
sleep(2)
driver.forward()
sleep(2)
driver.refresh()
sleep(2)
driver.close()

#ws to return height,width ,x & y axis of the browser
driver.get("https://www.netflix.com/in/")
res=driver.get_window_size()
print(res)
res1=driver.get_window_position()
print(res1)
res2=driver.get_window_rect()
print(res2)

#ws to resize the browser based on x,y ,width,height
driver.get("https://www.netflix.com/in/")
driver.maximize_window()
sleep(2)
driver.set_window_size(80,200)
sleep(2)
driver.set_window_position(80,-20)
sleep(2)
driver.set_window_rect(500,200,367,89)
"""