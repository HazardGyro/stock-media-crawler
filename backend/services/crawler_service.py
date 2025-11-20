from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from typing import List
from models.media import MediaItem, MediaType

class CrawlerService:
    def search_all(self, query: str, media_type: MediaType) -> List[MediaItem]:
        results = []
        print(f"Starting Selenium search for '{query}'...")
        
        # Setup Chrome options
        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")
        chrome_options.add_argument("--disable-gpu")
        chrome_options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36")
        
        # Initialize driver
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=chrome_options)
        
        try:
            # Run all scrapers
            results.extend(self._scrape_pexels(driver, query, media_type))
            results.extend(self._scrape_pixabay(driver, query, media_type))
            results.extend(self._scrape_unsplash(driver, query, media_type))
        finally:
            driver.quit()
            
        return results

    def _scrape_pexels(self, driver, query: str, media_type: MediaType) -> List[MediaItem]:
        results = []
        try:
            url = f"https://www.pexels.com/search/{query}/"
            if media_type == MediaType.VIDEO:
                url = f"https://www.pexels.com/search/videos/{query}/"
            
            print(f"Navigating to Pexels: {url}")
            driver.get(url)
            
            # Wait for articles to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "article"))
            )
            
            articles = driver.find_elements(By.TAG_NAME, "article")[:10]
            for article in articles:
                try:
                    img = article.find_element(By.TAG_NAME, "img")
                    src = img.get_attribute("src") or img.get_attribute("data-src")
                    alt = img.get_attribute("alt") or query
                    
                    if src and "blank" not in src:
                        results.append(MediaItem(
                            id=f"pexels-{len(results)}",
                            title=alt,
                            url=src,
                            thumbnail_url=src,
                            source="Pexels",
                            media_type=media_type
                        ))
                except Exception as e:
                    continue
                    
            print(f"Pexels returned {len(results)} results")
        except Exception as e:
            print(f"Pexels Selenium Error: {e}")
        return results

    def _scrape_pixabay(self, driver, query: str, media_type: MediaType) -> List[MediaItem]:
        results = []
        try:
            url = f"https://pixabay.com/images/search/{query}/"
            if media_type == MediaType.VIDEO:
                url = f"https://pixabay.com/videos/search/{query}/"
                
            print(f"Navigating to Pixabay: {url}")
            driver.get(url)
            
            # Wait a bit for images to load
            import time
            time.sleep(2)
            
            imgs = driver.find_elements(By.TAG_NAME, "img")
            count = 0
            for img in imgs:
                try:
                    src = img.get_attribute("src")
                    alt = img.get_attribute("alt") or query
                    
                    if src and "blank.gif" not in src and "pixabay.com" in src:
                        results.append(MediaItem(
                            id=f"pixabay-{count}",
                            title=alt,
                            url=src,
                            thumbnail_url=src,
                            source="Pixabay",
                            media_type=media_type
                        ))
                        count += 1
                        if count >= 10:
                            break
                except Exception:
                    continue
                    
            print(f"Pixabay returned {len(results)} results")
        except Exception as e:
            print(f"Pixabay Selenium Error: {e}")
        return results

    def _scrape_unsplash(self, driver, query: str, media_type: MediaType) -> List[MediaItem]:
        if media_type == MediaType.VIDEO:
            return []
        results = []
        try:
            url = f"https://unsplash.com/s/photos/{query}"
            print(f"Navigating to Unsplash: {url}")
            driver.get(url)
            
            # Wait for figures to load
            WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.TAG_NAME, "figure"))
            )
            
            figures = driver.find_elements(By.TAG_NAME, "figure")[:10]
            for fig in figures:
                try:
                    img = fig.find_element(By.TAG_NAME, "img")
                    src = img.get_attribute("src")
                    alt = img.get_attribute("alt") or query
                    
                    if src:
                        results.append(MediaItem(
                            id=f"unsplash-{len(results)}",
                            title=alt,
                            url=src,
                            thumbnail_url=src,
                            source="Unsplash",
                            media_type=media_type
                        ))
                except Exception:
                    continue
                    
            print(f"Unsplash returned {len(results)} results")
        except Exception as e:
            print(f"Unsplash Selenium Error: {e}")
        return results
