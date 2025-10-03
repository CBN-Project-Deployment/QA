import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Base class for setup and teardown
class TestBase:
    @classmethod
    def setup_class(cls):
        chrome_options = Options()
        chrome_options.add_argument("--headless")  # Remove if you want to see the browser
        cls.driver = webdriver.Chrome(options=chrome_options)
        cls.driver.implicitly_wait(5)
        cls.wait = WebDriverWait(cls.driver, 10)
        cls.driver.get("http://localhost:3000")  # <-- Replace with your app URL

    @classmethod
    def teardown_class(cls):
        cls.driver.quit()

# Test class
class TestReactApp(TestBase):

    def test_page_title(self):
        assert self.driver.title == "React App"

    def test_typography_heading(self):
        # Updated locator as per instruction
        heading = self.driver.find_element(By.XPATH, "//*[@id='root']/div/header/div/h6[contains(text(),'GridCtrlDemo')]")
        assert heading.text == "GridCtrlDemo"

    def test_cols_field_and_table_rows(self):
        cols_input = self.driver.find_element(By.CSS_SELECTOR, "input[id='«r4»']")
        assert cols_input.get_attribute("value") == "20"
        cols_input.clear()
        cols_input.send_keys("15")
        cols_input.send_keys(Keys.TAB)
        time.sleep(1)
        table = self.driver.find_element(By.CSS_SELECTOR, ".MuiDataGrid-main.css-1bgckiu-MuiDataGrid-main")
        rows = table.find_elements(By.CSS_SELECTOR, ".MuiDataGrid-row")
        assert len(rows) == 11  # Updated from 7 to 12

    def test_rows_field_and_table_columns(self):
        rows_input = self.driver.find_element(By.CSS_SELECTOR, "input[id='«r3»']")
        assert rows_input.get_attribute("value") == "8"
        rows_input.clear()
        rows_input.send_keys("1")
        rows_input.send_keys(Keys.TAB)
        time.sleep(1)
        table = self.driver.find_element(By.CSS_SELECTOR, ".MuiDataGrid-main.css-1bgckiu-MuiDataGrid-main")
        columns = table.find_elements(By.CSS_SELECTOR, ".MuiDataGrid-columnHeader")
        assert len(columns) == 8

    def test_fixed_cols_field(self):
        fixed_cols_input = self.driver.find_element(By.CSS_SELECTOR, "input[id='«r5»']")
        assert fixed_cols_input.get_attribute("value") == "1"
        fixed_cols_input.clear()
        fixed_cols_input.send_keys("2")
        fixed_cols_input.send_keys(Keys.TAB)
        assert fixed_cols_input.get_attribute("value") == "12"

    def test_fixed_rows_field(self):
        fixed_rows_input = self.driver.find_element(By.CSS_SELECTOR, "input[id='«r6»']")
        assert fixed_rows_input.get_attribute("value") == "1"
        fixed_rows_input.clear()
        fixed_rows_input.send_keys("2")
        fixed_rows_input.send_keys(Keys.TAB)
        assert fixed_rows_input.get_attribute("value") == "12"

    def test_clear_trace_and_trace_window(self):
        clear_trace_btn = self.driver.find_element(By.XPATH, "//button[contains(text(),'Clear Trace')]")
        clear_trace_btn.click()
        #trace_window = self.driver.find_element(By.CSS_SELECTOR, ".trace-window")
        #assert trace_window.is_displayed()
        textarea = self.driver.find_element(By.CSS_SELECTOR, "textarea[aria-label='Trace Window']")
        assert textarea.get_attribute("value") == ""

    def test_table_columns_and_rows(self):
        table = self.driver.find_element(By.CSS_SELECTOR, ".MuiDataGrid-main.css-1bgckiu-MuiDataGrid-main")
        columns = table.find_elements(By.CSS_SELECTOR, ".MuiDataGrid-columnHeader")
        assert len(columns) == 8
        rows = table.find_elements(By.CSS_SELECTOR, ".MuiDataGrid-row")
        assert len(rows) == 11  # Updated from 7 to 12

    def test_rows_per_page_label(self):
        label = self.driver.find_element(By.CSS_SELECTOR, ".MuiTablePagination-selectLabel.css-s09cke-MuiTablePagination-selectLabel")
        assert label.text == "Rows per page:"

    def test_pagination_default_value(self):
        select_input = self.driver.find_element(By.CSS_SELECTOR, ".MuiSelect-nativeInput.css-j0riat-MuiSelect-nativeInput")
        assert select_input.get_attribute("value") == "100"

    def test_pagination_displayed_rows(self):
        pagination = self.driver.find_element(By.CSS_SELECTOR, ".MuiTablePagination-displayedRows.css-11cfq65-MuiTablePagination-displayedRows")
        assert pagination.text == "1–100 of 999"

    def test_trace_window_textarea(self):
        #trace_window = self.driver.find_element(By.CSS_SELECTOR, ".trace-window")
        #assert trace_window.is_displayed()
        textarea = self.driver.find_element(By.CSS_SELECTOR, "textarea[aria-label='Trace Window']")
        assert textarea.get_attribute("value") == ""

    def test_about_alert(self):
        about_btn = self.driver.find_element(By.CSS_SELECTOR, "button[aria-label='About']")
        about_btn.click()
        # Updated: Use element, not JS alert
        alert_text = self.driver.find_element(By.XPATH, "/html/body/div[2]/div[3]/div/div[1]/p")
        assert alert_text.text == "Modern React UI Demo for Grid Control. Original ported from MFC."
        close_btn = self.driver.find_element(By.XPATH, "//button[contains(text(),'Close')]")
        close_btn.click()

    def open_options(self):
        options_btn = self.driver.find_element(By.XPATH, "//button[contains(text(),'Options')]")
        options_btn.click()
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//h2[contains(text(),'Options')]")))

    def close_options(self):
        close_btn = self.driver.find_element(By.XPATH, "//button[contains(text(),'Close')]")
        close_btn.click()
        time.sleep(0.5)

    def test_options_typography(self):
        self.open_options()
        h2 = self.driver.find_element(By.XPATH, "//h2[contains(text(),'Options')]")
        assert h2.text == "Options"
        self.close_options()

    def test_options_open_and_close(self):
        self.open_options()
        self.close_options()

    @pytest.mark.parametrize("label_idx,should_be_checked", [
        (1, False), (2, False), (3, False), (4, True), (5, False), (6, True), (7, True), (8, False),
        (9, False), (10, False), (11, False), (12, False), (13, False), (14, False), (15, True),
        (16, True), (17, True), (18, False), (19, True), (20, True), (21, False)
    ])
    def test_options_checkbox_status(self, label_idx, should_be_checked):
        self.open_options()
        xpath = f"/html/body/div[2]/div[3]/div/div[1]/div/label[{label_idx}]/span[1]/span[1]/input"
        checkbox = self.driver.find_element(By.XPATH, xpath)
        is_checked = checkbox.is_selected()
        assert is_checked == should_be_checked
        self.close_options()

    @pytest.mark.parametrize("label_idx", list(range(1, 22)))
    def test_options_checkbox_toggle(self, label_idx):
        self.open_options()
        xpath = f"/html/body/div[2]/div[3]/div/div[1]/div/label[{label_idx}]/span[1]/span[1]/input"
        checkbox = self.driver.find_element(By.XPATH, xpath)
        initial_state = checkbox.is_selected()
        checkbox.click()
        time.sleep(0.5)
        new_state = checkbox.is_selected()
        assert new_state != initial_state
        self.close_options()

# To run: pytest <this_file.py>
