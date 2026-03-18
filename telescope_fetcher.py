"""Telescope profile data extraction using Selenium."""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from typing import Tuple, List, Optional


class TelescopeError(Exception):
    pass


class TelescopeFetcher:
    """Fetches skills data from EPAM Telescope profiles via Selenium."""

    def __init__(self, user_id: str):
        self.user_id = user_id
        self.driver = None
        self.url = f"https://next.telescope.epam.com/telescope/profile?p=%2Fembedded%2Fpeople%2Fprofile%2F{user_id}%2Fskills%3Fview%3Dtree%26expanded%3Dtrue%26level%3DAdvanced"

    def fetch_all(self) -> Tuple[str, List[str]]:
        try:
            self.driver = self._setup_driver()
            self.driver.get(self.url)
            self._wait_for_page_load(timeout=30)
            self._handle_authentication()

            WebDriverWait(self.driver, 20).until(EC.presence_of_element_located((By.TAG_NAME, 'iframe')))
            iframes = self.driver.find_elements(By.TAG_NAME, 'iframe')

            summary = None
            skills = []

            if iframes:
                for iframe in iframes:
                    if not summary:
                        summary = self._search_rtv_in_iframe(iframe)

                    iframe_skills = self._extract_skills_from_iframe(iframe)
                    if iframe_skills:
                        skills.extend(iframe_skills)

            if not summary:
                raise TelescopeError("Could not extract skills summary")

            if not skills:
                raise TelescopeError("Could not extract advanced skills")

            skills = list(dict.fromkeys(skills))
            return summary, skills

        except TelescopeError:
            raise
        except Exception as e:
            raise TelescopeError(f"Fetch error: {str(e)}")
        finally:
            self._cleanup()

    def _setup_driver(self):
        try:
            options = webdriver.ChromeOptions()
            options.add_experimental_option("detach", False)
            options.add_experimental_option("excludeSwitches", ["enable-automation"])
            options.add_experimental_option('useAutomationExtension', False)
            options.add_argument('--disable-blink-features=AutomationControlled')

            service = Service(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)
            driver.maximize_window()
            return driver

        except Exception as e:
            raise TelescopeError(f"WebDriver init failed: {str(e)}")

    def _wait_for_page_load(self, timeout: int = 30):
        if not self.driver:
            return

        WebDriverWait(self.driver, timeout).until(
            lambda d: d.execute_script('return document.readyState') == 'complete'
        )
        time.sleep(3)

    def _handle_authentication(self):
        current_url = self.driver.current_url

        if "login" in current_url.lower() or "auth" in current_url.lower():
            print("Please log in to EPAM Telescope in the browser window...")

            authenticated = False
            max_auth_wait = 180
            start_time = time.time()

            while not authenticated and (time.time() - start_time) < max_auth_wait:
                time.sleep(2)
                current_url = self.driver.current_url
                if "login" not in current_url.lower() and "auth" not in current_url.lower():
                    authenticated = True
                    print("✓ Authentication successful")
                    time.sleep(5)

            if not authenticated:
                raise TelescopeError("Authentication timeout (3 minutes)")

    def _search_rtv_in_iframe(self, iframe) -> Optional[str]:
        try:
            self.driver.switch_to.frame(iframe)
            time.sleep(2)

            try:
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, 'body')))
            except:
                pass

            try:
                element = WebDriverWait(self.driver, 5).until(
                    EC.presence_of_element_located((By.CSS_SELECTOR, '[data-testid="rtv"]'))
                )
                rtv_value = element.text.strip()
                if rtv_value:
                    return rtv_value
            except:
                pass

            return None

        except Exception:
            return None
        finally:
            try:
                self.driver.switch_to.default_content()
            except:
                pass

    def _extract_skills_from_iframe(self, iframe) -> Optional[List[str]]:
        try:
            self.driver.switch_to.frame(iframe)
            time.sleep(3)

            try:
                WebDriverWait(self.driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, 'body')))
            except:
                pass

            skills = []

            try:
                WebDriverWait(self.driver, 10).until(
                    EC.presence_of_element_located(
                        (By.XPATH, "//*[contains(@data-testid, 'skill') or contains(@data-testid, 'Skill')]")
                    )
                )

                elements = self.driver.find_elements(
                    By.XPATH,
                    "//*[contains(@data-testid, 'skill') or contains(@data-testid, 'Skill')]"
                )

                if elements:
                    for element in elements:
                        text = element.text.strip()
                        if text and 2 < len(text) < 100:
                            skills.append(text)

                    skills = list(dict.fromkeys(skills))
                    if skills:
                        return skills

            except:
                pass

            return None

        except Exception:
            return None
        finally:
            try:
                self.driver.switch_to.default_content()
            except:
                pass


    def _cleanup(self):
        if self.driver:
            try:
                self.driver.quit()
            except Exception:
                pass
