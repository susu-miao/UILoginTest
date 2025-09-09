import time

import pytest

from selenium import webdriver
from selenium.common import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self):
        # 设置chrome驱动
        self.driver = webdriver.Chrome()
        self.driver.get("https://practicetestautomation.com/practice/")
        self.driver.maximize_window()
        self.driver.implicitly_wait(10)

        time.sleep(6)

        yield
        # 测试结束后关闭浏览器
        self.driver.quit()

    def test_login_page(self):
        tlp=self.driver.find_element(By.LINK_TEXT, "Test Login Page")
        tlp.click()

        time.sleep(2)

        self.driver.find_element(By.ID,"username").send_keys("student")
        self.driver.find_element(By.ID,"password").send_keys("Password123")
        submit_button = self.driver.find_element(By.ID,"submit")
        submit_button.click()

        WebDriverWait(self.driver, 10).until(
            EC.url_contains("practicetestautomation.com/logged-in-successfully/")
        )

        # 验证URL包含预期内容
        assert "practicetestautomation.com/logged-in-successfully/" in self.driver.current_url

        # 验证页面包含预期文本
        page_content = self.driver.find_element(By.TAG_NAME, "body").text
        assert any(text in page_content for text in ["Congratulations", "successfully logged in"])

        # 验证退出按钮显示
        logout_button = self.driver.find_element(By.LINK_TEXT, "Log out")
        assert logout_button.is_displayed()
        time.sleep(3)

    def test_exceptions(self):
        te = self.driver.find_element(By.LINK_TEXT, "Test Exceptions")
        te.click()

        time.sleep(2)

        add_button = self.driver.find_element(By.ID, "add_btn")
        add_button.click()

        try:
            row2_input = WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "row2"))
            )
            # 验证元素是否显示
            assert row2_input.is_displayed()
            print("成功找到并验证Row 2输入字段")
        except TimeoutException:
            pytest.fail("Row 2输入字段在10秒内没有出现")