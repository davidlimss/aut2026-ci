import sys
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By


# Membaca nama browser dari command line.
BROWSER = sys.argv[1].lower() if len(sys.argv) > 1 else "firefox"

# Membaca URL AUT dari command line.
AUT_URL = sys.argv[2] if len(sys.argv) > 2 else "http://localhost"


class AutParallelTest(unittest.TestCase):

    def setUp(self):
        # Memilih konfigurasi browser sesuai nilai matrix.
        if BROWSER == "firefox":
            options = webdriver.FirefoxOptions()

        elif BROWSER == "chrome":
            options = webdriver.ChromeOptions()

        elif BROWSER == "edge":
            options = webdriver.EdgeOptions()

        else:
            raise ValueError(
                f"Browser tidak didukung: {BROWSER}"
            )

        # Mengizinkan sertifikat tidak aman pada lingkungan testing.
        options.accept_insecure_certs = True

        # Selenium Hub pada container yang berjalan di runner.
        server = "http://localhost:4444"

        # Membuat Remote WebDriver sesuai browser.
        self.browser = webdriver.Remote(
            command_executor=server,
            options=options
        )

        # Menutup browser setelah pengujian selesai.
        self.addCleanup(self.browser.quit)

    def test_homepage(self):
        # Membuka halaman AUT.
        self.browser.get(AUT_URL)

        # Menyimpan screenshot dengan nama browser.
        self.browser.save_screenshot(
            f"screenshot-{BROWSER}.png"
        )

        # Hasil yang diharapkan.
        expected_result = "Welcome back, Guest!"

        # Mengambil elemen paragraf pada halaman AUT.
        actual_result = self.browser.find_element(
            By.TAG_NAME,
            "p"
        )

        # Memastikan teks yang diharapkan muncul.
        self.assertIn(
            expected_result,
            actual_result.text
        )


if __name__ == "__main__":
    # Argumen browser dan URL tidak diteruskan kepada unittest.
    unittest.main(
        argv=[sys.argv[0]],
        verbosity=2,
        warnings="ignore"
    )