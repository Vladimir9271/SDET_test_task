from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def scroll_to(element):
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});",
        element
    )

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)
driver.maximize_window()

try:
    driver.get("https://practice-automation.com/form-fields/")
    
    name = driver.find_element(By.ID, "name-input")
    name.send_keys("Vladimir")
    
    password = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
    password.send_keys("123456")

    checkbox = driver.find_element(By.ID, "drink2")
    scroll_to(checkbox)
    if not checkbox.is_selected():
        checkbox.click()
    
    checkbox = driver.find_element(By.ID, "drink3")
    if not checkbox.is_selected():
        checkbox.click()
        
    radio = driver.find_element(By.ID, "color3")
    radio.click()
    
    element = driver.find_element(By.ID, "automation")
    scroll_to(element)
    select = Select(element)
    select.select_by_index(1)
    
    elements = driver.find_elements(By.CSS_SELECTOR, "ul li")
    tools = []
    for element in elements:
        tools.append(element.text)
        
    count = len(tools)
    longest = max(tools, key=len)
    message = (
    f"Tools count: {count}\n"
    f"Longest tool: {longest}"
    )
    
    email = driver.find_element(By.ID, "email")
    scroll_to(email)
    email.send_keys("name@example.com")

    messag =  driver.find_element(By.ID, "message")
    messag.send_keys(message)
    

    button = driver.find_element(By.ID, "submit-btn")
    button.click()
    alert = wait.until(EC.alert_is_present())
    actual_text = alert.text
    assert actual_text == "Message received!"
    alert.accept()
finally:
    driver.quit()