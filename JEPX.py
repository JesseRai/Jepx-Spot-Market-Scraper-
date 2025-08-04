import os
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

download_dir = os.getcwd()
options = Options()
options.add_argument("--start-maximized")
options.add_experimental_option("prefs", {
    "download.default_directory": download_dir,
    "download.prompt_for_download": False,
    "download.directory_upgrade": True,
    "safebrowsing.enabled": True
})

driver = webdriver.Chrome(options=options)
driver.get("https://www.jepx.jp/electricpower/market-data/spot/")

wait = WebDriverWait(driver, 15)

time.sleep(3)
open_modal_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[data-dl='spot_summary']")))
open_modal_btn.click()

submit_download_btn = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "form button[type='submit'].dl-button")))
submit_download_btn.click()

timeout = 30
downloaded_file = None
for _ in range(timeout):
    time.sleep(1)
    files = [f for f in os.listdir(download_dir) if f.endswith(".csv") or f.endswith(".xls") or f.endswith(".xlsx")]
    if files:
        files.sort(key=lambda f: os.path.getmtime(os.path.join(download_dir, f)), reverse=True)
        downloaded_file = files[0]
        break

driver.quit()

if not downloaded_file:
    print("File did not download within timeout.")
    exit()

print("Loading file with original Japanese headers...")
file_path = os.path.join(download_dir, downloaded_file)

try:
    if downloaded_file.endswith(".csv"):
        df = pd.read_csv(file_path, encoding="cp932", dtype=str)
    else:
        df = pd.read_excel(file_path, dtype=str)
except Exception as e:
    print(f"Error reading file: {e}")
    exit()


cleaned_filename = "jepx_cleaned.csv"
df.to_csv(cleaned_filename, index=False, encoding="utf-8-sig")
print(f"File saved with original Japanese headers: {cleaned_filename}")

