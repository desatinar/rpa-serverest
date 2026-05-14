from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger import get_logger


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, 10)
        self.logger = get_logger()

    def wait_for_element(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))
    
    def click(self, locator, element_name='Elemento'):
        try:
            element = self.wait_for_element(locator)
            element.click()
        except Exception as e:
            self.logger.error(f'Erro ao clicar em {element_name}: {e}')
            raise

    def type_text(self, locator, text, element_name='Campo'):
        try:
            element = self.wait_for_element(locator)
            element.clear()
            element.send_keys(text)
            self.logger.info(f'Digitou "{text}" no campo: {element_name}')
        except Exception as e:
            self.logger.error(f'Erro ao digitar em {element_name}: {e}')
            raise