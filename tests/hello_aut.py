import sys
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By


class AutTest(unittest.TestCase):

    def setUp(self):
        # Membuat konfigurasi browser Firefox.
        options = webdriver.FirefoxOptions()

        # Mengabaikan kesalahan SSL atau sertifikat selama pengujian.
        options.add_argument("--ignore-ssl-errors=yes")
        options.add_argument("--ignore-certificate-errors")

        # Alamat Selenium Hub yang berjalan di GitHub Actions.
        server = "http://localhost:4444"

        # Membuat sesi Firefox melalui Selenium Remote WebDriver.
        self.browser = webdriver.Remote(
            command_executor=server,
            options=options
        )

        # Menutup browser setelah pengujian selesai.
        self.addCleanup(self.browser.quit)

    def test_homepage(self):
        # Mengambil URL AUT dari argumen command line.
        if len(sys.argv) > 1:
            url = sys.argv[1]
        else:
            url = "http://localhost"

        # Membuka halaman AUT.
        self.browser.get(url)

        # Teks yang diharapkan muncul pada halaman AUT.
        expected_result = "Welcome back, Guest!"

        # Mengambil elemen paragraf pada halaman.
        actual_result = self.browser.find_element(
            By.TAG_NAME,
            "p"
        )

        # Memastikan teks yang diharapkan ada pada paragraf.
        self.assertIn(
            expected_result,
            actual_result.text
        )


if __name__ == "__main__":
    unittest.main(
        argv=["first-arg-is-ignored"],
        verbosity=2,
        warnings="ignore"
    )