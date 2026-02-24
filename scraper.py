from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import pandas as pd
import time
from datetime import datetime

def setup_driver():
    """
    Sets up Chrome with options to look like a real user.
    """
    options = Options()
    # options.add_argument('--headless')  # Uncomment to run without opening browser
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36')

    driver = webdriver.Chrome(options=options)
    return driver

def get_search_url(search_term, page_number):
    """Build correct AbeBooks URL with proper pagination."""
    base = "https://www.abebooks.com/servlet/SearchResults"

    # URL encode the search term
    search_encoded = search_term.replace(' ', '%20')

    params1 = f"?ds=20&dym=on&kn={search_encoded}"
    params2 = f"&rollup=on&sortby=20"

    if page_number == 1:
        return base + params1 + params2
    else:
        spo = 20 * (page_number - 1)
        params3 = f"&sp=0&spo={spo}"
        return base + params1 + f"&p={page_number - 1}" + params2 + params3

def scrape_page_selenium(driver, url):
    """Scrape a single page of results."""
    driver.get(url)

    # Wait for first and last book
    WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "li.result-item"))
    )
    time.sleep(3)  # Buffer for any remaining loading

    books = []

    # Get all book listings
    listings = driver.find_elements(By.CSS_SELECTOR, "ul.result-block > li.result-item")

    print(f"  Found {len(listings)} listings")

    for idx, listing in enumerate(listings):
        print(f"--- Processing listing #{idx+1} (ID: {listing.get_attribute('id')}) ---")

        try:
            book_id = listing.get_attribute('id')

            # Title
            title = listing.find_element(By.CSS_SELECTOR, "h2.title span").text.strip()

            # Link
            link = listing.find_element(By.CSS_SELECTOR, "h2.title a").get_attribute('href')

            # Price - get first one if multiple
            price_elem = listing.find_element(By.CSS_SELECTOR, "p.item-price")
            price_text = price_elem.text.strip()
            price = float(price_text.replace('US$', '').replace('$', '').strip())

            books.append({
                'book_id': book_id,
                'title': title,
                'price': price,
                'link': link,
                'scraped_at': datetime.now().isoformat()
            })

        except Exception as e:
            print(f"  Error on listing {idx}: {e}")
            continue

    return books

def main():
    search_term = "machine learning"
    num_pages = 3

    driver = setup_driver()

    try:
        all_books = []

        for page in range(1, num_pages + 1):
            url = get_search_url(search_term, page)
            print(f"\n{'='*60}")
            print(f"Scraping page {page}/{num_pages}")
            print(f"URL: {url}")

            books = scrape_page_selenium(driver, url)
            all_books.extend(books)

            print(f"  Extracted {len(books)} books")
            print(f"  Total so far: {len(all_books)}")

            if page < num_pages:
                time.sleep(3)  # Polite delay

        # Create DataFrame
        df = pd.DataFrame(all_books)

        print(f"\n{'='*60}")
        print(f"RESULTS:")
        print(f"Total books scraped: {len(df)}")
        print(f"Unique book IDs: {df['book_id'].nunique()}")
        print(f"Unique titles: {df['title'].nunique()}")

        # Price analysis
        print(f"\nPrice distribution:")
        print(f"  Min: ${df['price'].min():.2f}")
        print(f"  Max: ${df['price'].max():.2f}")
        print(f"  Mean: ${df['price'].mean():.2f}")
        print(f"  Median: ${df['price'].median():.2f}")

        # Save
        filename = f'books_{search_term.replace(" ", "_")}.csv'
        df.to_csv(filename, index=False)
        print(f"\nSaved {len(df)} unique books to {filename}")

    finally:
        driver.quit()

if __name__ == "__main__":
    main()
