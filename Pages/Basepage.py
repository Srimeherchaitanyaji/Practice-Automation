import time
import pytest
import requests
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys



class BasePage():
    def __init__(self, driver):
        print(f'[DEBUG] BasePage initialized with driver: {type(driver)}, value: {driver}')
        self.driver = driver
        if self.driver is None:
            print("WARNING! driver is None in BasePage.")

  
    def findelement(self,locator):
        try:
            wait = WebDriverWait(self.driver,10)
            wait.until(EC.visibility_of_element_located(locator))
            element = self.driver.find_element(*locator)
            return element
        except Exception as e:
            print(f"Error finding element {locator}: {e}")
            return None
        
    
    
    def click_button(self, element):
        try:
            web_element = self.findelement(element)
            web_element.click()
            return True
        except Exception as e:
            print(f"Error clicking on element {element}: {e}")
            return False

   # Add this method
    def take_SS_from_keyboard(self):
        try:
            action = ActionChains(self.driver)
            action.key_down(Keys.COMMAND).key_down(Keys.SHIFT).send_keys('3').key_up(Keys.SHIFT).key_up(Keys.COMMAND).perform()
            self.driver.save_screenshot("screenshot.png")
            print("SS has taken successfully")
        except Exception as e:
            print(f"Error taking screenshot with keyboard: {e}")
            return False

    


    def findelements(self, locator):
        return self.driver.find_elements(locator)
    
    
        

    def send_keys(self, locator, text):
        element = self.findelement(locator)
        element.clear()
        element.send_keys(text)

    def check_broken_links(self, locator):
        links = self.findelements(locator)
        broken_links = []
        for link in links:
            url = link.get_attribute("href")
            text = link.text or url  # fallback if no text
            if url and url.startswith("http"):
                try:
                    response = requests.head(url, allow_redirects=True, timeout=5)
                    if response.status_code >= 400:
                        broken_links.append(f"{text} -> {url} [Status: {response.status_code}]")
                except requests.RequestException as e:
                    self.take_SS_from_keyboard()
                    broken_links.append(f"{text} -> {url} [Error: {str(e)}]")
        return broken_links


    def accept_alert(self):
        try:
            WebDriverWait(self.driver, 5).until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            alert.accept()
            return True
        except Exception as e:
            print(f"Error accepting alert: {e}")
            return False
        
    def read_alert_text(self):
        try:
            alert = self.driver.switch_to.alert
            print(f"Alert text: {alert.text}")
            return alert.text
        except Exception as e:
            print(f"Error reading alert text: {e}")
            return None
        
    def select_dropdown_option(self,locator,option):
        try:
            dropdown = self.find_element(locator)
            select = Select(dropdown)
            select.select_by_visible_text(option)
            return True
        except Exception as e:
            print(f"Error selecting dropdown option {option}: {e}")
            return False
        
    def scroll_to_element(self,locator):
        try:
            element = self.find_element(locator)
            self.driver.execute_script('arguments[0].scrollIntoView(false)',element)
        except Exception as e:
            return False

    def mouse_hover(self,locator):
        element = self.find_element(locator)
        self.scroll_to_element(locator)
        try:
            actions = ActionChains(self.driver)
            actions.move_to_element(element).perform()
            time.sleep(3)
            return True
        except Exception as e:
            print(e)
            return []
        
    def get_all_course_prices(self,locator):
        price_list = []
        try:
            element = self.find_elements(locator)
            for i in element:
                price = i.text
                price_list.append(price)
            return price_list
        except Exception as e:
            print(e)
            return []


        
    
   




                    




        