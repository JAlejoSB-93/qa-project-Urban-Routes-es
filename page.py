from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class UrbanRoutesPage:
    # Direcciones
    from_field = (By.ID, 'from')
    to_field = (By.ID, 'to')

    # Botón inicial
    request_taxi_button = (By.XPATH, "//button[contains(text(), 'Pedir un taxi')]")

    # Confirmar el pedido
    order_button = (By.CSS_SELECTOR, 'button.smart-button')

    # Tarifa
    comfort_tariff = (By.XPATH, "//div[@class='tcard-title' and text()='Comfort']")
    # Tarjeta
    comfort_tariff_card = (By.XPATH, "//div[@class='tcard-title' and text()='Comfort']/..")

    # Teléfono
    phone_button = (By.CLASS_NAME, 'np-text')
    phone_field = (By.ID, 'phone')
    next_button = (By.XPATH, "//button[text()='Siguiente']")
    code_field = (By.ID, 'code')
    confirm_phone_button = (By.XPATH, "//button[text()='Confirmar']")


    payment_method_button = (By.CLASS_NAME, 'pp-text')
    payment_method_value = (By.CSS_SELECTOR, '.pp-button .pp-value-text')
    add_card_button = (By.CLASS_NAME, 'pp-plus')
    card_number_field = (By.ID, 'number')
    card_code_field = (By.CSS_SELECTOR, '.card-input#code')
    #Agregar tarjeta
    link_card_button = (By.XPATH, "//button[text()='Agregar']")
    close_payment_modal_button = (By.XPATH,
                                  "//div[contains(@class, 'payment-picker') and contains(@class, 'open')]"
                                  "//button[@class='close-button section-close']")

    # Mensaje para el conductor
    message_field = (By.ID, 'comment')

    # Extras
    blanket_and_tissues_switch = (By.XPATH,
                                  "//div[text()='Manta y pañuelos']/..//div[@class='switch']")
    blanket_and_tissues_input = (By.XPATH,
                                 "//div[text()='Manta y pañuelos']/..//input[@class='switch-input']")

    ice_cream_plus_button = (By.XPATH, "//div[text()='Helado']/..//div[@class='counter-plus']")
    ice_cream_counter = (By.XPATH,
                         "//div[text()='Helado']/..//div[@class='counter-value']")


    car_search_modal = (By.CLASS_NAME, 'order-body')
    #Título del emergente: "Buscar automóvil" ...
    order_header_title = (By.CLASS_NAME, 'order-header-title')
    #ya hay conductor asignado
    driver_info_section = (By.CLASS_NAME, 'order-number')

    def __init__(self, driver):
        self.driver = driver

    # --- Ruta ---
    def set_from(self, from_address):
        element = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(self.from_field)
        )
        element.send_keys(from_address)

    def set_to(self, to_address):
        element = WebDriverWait(self.driver, 20).until(
            EC.visibility_of_element_located(self.to_field)
        )
        element.send_keys(to_address)

    def set_route(self, from_address, to_address):
        self.set_from(from_address)
        self.set_to(to_address)

    def get_from(self):
        return self.driver.find_element(*self.from_field).get_property('value')

    def get_to(self):
        return self.driver.find_element(*self.to_field).get_property('value')

    # --- Botones de pedido ---
    def click_request_taxi_button(self):
        """Botón inicial que despliega las tarifas."""
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.request_taxi_button)
        ).click()

    def click_order_button(self):

        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.order_button)
        ).click()

    # --- Tarifa ---
    def select_comfort_tariff(self):
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.comfort_tariff)
        ).click()

        WebDriverWait(self.driver, 15).until(lambda driver: self.is_comfort_tariff_active())

    def is_comfort_tariff_active(self):
        card = self.driver.find_element(*self.comfort_tariff_card)
        return "active" in card.get_attribute("class")

    # --- Teléfono ---
    def set_phone(self, phone_number):
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.phone_button)
        ).click()

        phone_input = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.phone_field)
        )
        phone_input.send_keys(phone_number)

        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.next_button)
        ).click()

    def confirm_phone_code(self, code):
        code_input = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.code_field)
        )
        code_input.send_keys(code)

        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.confirm_phone_button)
        ).click()

    def get_phone(self):
        return self.driver.find_element(*self.phone_button).text

    # --- Tarjeta ---
    def add_credit_card(self, card_number, card_code):
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.payment_method_button)
        ).click()

        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.add_card_button)
        ).click()

        card_field = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.card_number_field)
        )
        card_field.click()
        card_field.send_keys(card_number)

        cvv_field = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.card_code_field)
        )
        cvv_field.click()
        cvv_field.send_keys(card_code)
        cvv_field.send_keys(Keys.TAB)  # quita el foco del CVV para activar el botón "Agregar"

        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.link_card_button)
        ).click()

        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.close_payment_modal_button)
        ).click()

    def get_payment_method(self):
        return WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.payment_method_value)
        ).text

    # --- Mensaje para el conductor ---
    def set_message(self, message):
        message_input = WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.message_field)
        )
        message_input.send_keys(message)

    def get_message(self):
        return self.driver.find_element(*self.message_field).get_property('value')

    # --- Extras ---
    def scroll_to_element(self, locator):

        element = WebDriverWait(self.driver, 15).until(
            EC.presence_of_element_located(locator)
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)

    def select_blanket_and_tissues(self):
        self.scroll_to_element(self.blanket_and_tissues_switch)
        WebDriverWait(self.driver, 15).until(
            EC.element_to_be_clickable(self.blanket_and_tissues_switch)
        ).click()

    def get_blanket_status(self):
        return self.driver.find_element(*self.blanket_and_tissues_input).is_selected()

    def add_ice_creams(self, quantity=2):
        for _ in range(quantity):

            self.scroll_to_element(self.ice_cream_plus_button)
            WebDriverWait(self.driver, 15).until(
                EC.element_to_be_clickable(self.ice_cream_plus_button)
            ).click()

    def get_ice_cream_count(self):
        return self.driver.find_element(*self.ice_cream_counter).text

    # --- Pedido ---
    def wait_for_search_modal(self):

        WebDriverWait(self.driver, 30).until(
            EC.text_to_be_present_in_element(self.order_header_title, 'Buscar')
        )

    def is_search_modal_visible(self):
        return self.driver.find_element(*self.car_search_modal).is_displayed()

    def get_order_title(self):
        return WebDriverWait(self.driver, 15).until(
            EC.visibility_of_element_located(self.order_header_title)
        ).text

    def wait_for_driver_info(self, timeout=60):

        wait = WebDriverWait(self.driver, timeout)
        wait.until(EC.text_to_be_present_in_element(self.order_header_title, 'El conductor llegará'))
        return wait.until(EC.visibility_of_element_located(self.driver_info_section))