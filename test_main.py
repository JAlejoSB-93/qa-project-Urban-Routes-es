import data
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from helpers import retrieve_phone_code
from page import UrbanRoutesPage


class TestUrbanRoutes:
    driver = None

    def setup_method(self):
        options = Options()
        options.set_capability("goog:loggingPrefs", {"performance": "ALL"})
        self.driver = webdriver.Chrome(options=options)

    def teardown_method(self):
        if self.driver:
            self.driver.quit()

    def open_page_with_route(self):

        self.driver.get(data.urban_routes_url)
        routes_page = UrbanRoutesPage(self.driver)
        routes_page.set_route(data.address_from, data.address_to)
        return routes_page

#Test_1
    def test_set_route(self):
        routes_page = self.open_page_with_route()
        assert routes_page.get_from() == data.address_from
        assert routes_page.get_to() == data.address_to

#Test_2
    def test_select_comfort_tariff(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_tariff()
        assert routes_page.is_comfort_tariff_active() is True

#Test_3
    def test_set_phone(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.set_phone(data.phone_number)
        phone_code = retrieve_phone_code(self.driver)
        routes_page.confirm_phone_code(phone_code)
        assert routes_page.get_phone() == data.phone_number

#Test_4
    def test_add_credit_card(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.add_credit_card(data.card_number, data.card_code)
        assert routes_page.get_payment_method() == "Tarjeta"

#Test_5
    def test_set_message(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.set_message(data.message_for_driver)
        assert routes_page.get_message() == data.message_for_driver

#Test_6
    def test_select_blanket_and_tissues(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.select_blanket_and_tissues()
        assert routes_page.get_blanket_status() is True

#Test_7
    def test_add_ice_creams(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.add_ice_creams()
        assert routes_page.get_ice_cream_count() == '2'

#Test_8
    def test_request_taxi_and_wait_modal(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.set_message(data.message_for_driver)  # sin mensaje no se abre el modal
        routes_page.click_order_button()
        routes_page.wait_for_search_modal()
        assert routes_page.is_search_modal_visible() is True
        assert "Buscar automóvil" in routes_page.get_order_title()

#Test_9
    def test_wait_for_driver_info(self):
        routes_page = self.open_page_with_route()
        routes_page.click_request_taxi_button()
        routes_page.select_comfort_tariff()
        routes_page.set_message(data.message_for_driver)  # sin mensaje no se abre el modal
        routes_page.click_order_button()
        routes_page.wait_for_search_modal()
        routes_page.wait_for_driver_info()
        assert "El conductor llegará" in routes_page.get_order_title()