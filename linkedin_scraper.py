"""
LinkedIn web scraper using Selenium
"""

import time
import re
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import os

class LinkedInScraper:
    def __init__(self, email, password):
        self.email = email
        self.password = password
        self.driver = None
        self.setup_driver()
    
    def setup_driver(self):
        """Setup Chrome driver with appropriate options"""
        options = webdriver.ChromeOptions()
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        # Use local chromedriver
        driver_path = os.path.join(os.getcwd(), 'chromedriver-mac-arm64', 'chromedriver')
        
        if not os.path.exists(driver_path):
            print(f"ChromeDriver not found at {driver_path}")
            print("Please make sure chromedriver is downloaded and extracted")
            raise FileNotFoundError(f"ChromeDriver not found at {driver_path}")
        
        service = Service(driver_path)
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.execute_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")
    
    def login(self):
        """Login to LinkedIn"""
        try:
            print("Navigating to LinkedIn login page...")
            self.driver.get('https://www.linkedin.com/login')
            
            # Wait for login form
            wait = WebDriverWait(self.driver, 15)
            
            print("Waiting for login form...")
            # Enter credentials
            email_field = wait.until(EC.presence_of_element_located((By.ID, "username")))
            password_field = self.driver.find_element(By.ID, "password")
            
            print("Entering credentials...")
            email_field.clear()
            email_field.send_keys(self.email)
            time.sleep(1)
            
            password_field.clear()
            password_field.send_keys(self.password)
            time.sleep(1)
            
            # Click login
            print("Clicking login button...")
            login_button = self.driver.find_element(By.XPATH, "//button[@type='submit']")
            login_button.click()
            
            # Wait a bit for the page to process
            time.sleep(3)
            
            # Check current URL to see what happened
            current_url = self.driver.current_url
            print(f"Current URL after login attempt: {current_url}")
            
            # Check for various possible outcomes
            if "challenge" in current_url or "checkpoint" in current_url:
                print("⚠️  LinkedIn security challenge detected!")
                print("Please complete the challenge manually in the browser window")
                input("Press Enter after completing the challenge...")
            elif "feed" in current_url or "mynetwork" in current_url:
                print("✓ Successfully logged in!")
            else:
                # Wait a bit more and check again
                time.sleep(5)
                current_url = self.driver.current_url
                if "feed" in current_url or "mynetwork" in current_url:
                    print("✓ Successfully logged in!")
                else:
                    print(f"⚠️  Unexpected page after login: {current_url}")
                    print("Please check the browser window")
                    
        except TimeoutException:
            print("❌ Timeout waiting for login elements")
            print(f"Current URL: {self.driver.current_url}")
            raise
        except Exception as e:
            print(f"❌ Login error: {e}")
            print(f"Current URL: {self.driver.current_url}")
            raise
    
    def get_connections(self):
        """Get list of 1st level connections"""
        connections = []
        
        # Navigate to connections page
        self.driver.get('https://www.linkedin.com/mynetwork/invite-connect/connections/')
        
        # Wait for page to load
        time.sleep(3)
        
        # Scroll and collect connections
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        
        while True:
            # Get connection elements
            connection_elements = self.driver.find_elements(
                By.CSS_SELECTOR, 
                "[data-test-component='connections-member-item']"
            )
            
            for element in connection_elements:
                try:
                    connection = self.extract_connection_info(element)
                    if connection and connection not in connections:
                        connections.append(connection)
                except Exception as e:
                    print(f"Error extracting connection: {e}")
                    continue
            
            # Scroll down
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(2)
            
            # Check if we've reached the end
            new_height = self.driver.execute_script("return document.body.scrollHeight")
            if new_height == last_height:
                break
            last_height = new_height
        
        return connections
    
    def extract_connection_info(self, element):
        """Extract connection information from element"""
        try:
            # Name
            name_element = element.find_element(By.CSS_SELECTOR, "span[aria-hidden='true']")
            name = name_element.text.strip()
            
            # Title and company (usually in the same element)
            title_elements = element.find_elements(By.CSS_SELECTOR, ".mn-connection-card__details")
            title_company = ""
            if title_elements:
                title_company = title_elements[0].text.strip()
            
            # Split title and company
            title, company = self.parse_title_company(title_company)
            
            # Profile URL
            profile_link = element.find_element(By.CSS_SELECTOR, "a")
            profile_url = profile_link.get_attribute('href')
            
            return {
                'name': name,
                'title': title,
                'company': company,
                'profile_url': profile_url,
                'raw_title_company': title_company
            }
            
        except NoSuchElementException:
            return None
    
    def parse_title_company(self, title_company_text):
        """Parse title and company from combined text"""
        if " at " in title_company_text:
            parts = title_company_text.split(" at ", 1)
            return parts[0].strip(), parts[1].strip()
        elif " | " in title_company_text:
            parts = title_company_text.split(" | ", 1)
            return parts[0].strip(), parts[1].strip()
        else:
            return title_company_text.strip(), ""
    
    def close(self):
        """Close the browser"""
        if self.driver:
            self.driver.quit()