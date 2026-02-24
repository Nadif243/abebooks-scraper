# AbeBooks Book Price Scraper

Web scraper that collects book data from AbeBooks search results using Selenium for browser automation.

## Features
- Scrapes book title, price, and product link across multiple pages
- Handles dynamic content and pagination
- Exports to CSV with timestamps

## Tech Stack
- **Python 3.x**
- **Selenium WebDriver** - Browser automation for dynamic content
- **Pandas** - Data processing and CSV export

### Configuration

Edit these variables in `scraper.py`:
```python
search_term = "machine learning"  # Search query
num_pages = 3                      # Number of pages to scrape
```

### Output

Creates `books_{search_term}.csv` with columns:
- `book_id` - AbeBooks internal ID
- `title` - Book title
- `price` - Price in USD
- `link` - Product URL
- `scraped_at` - Timestamp of scraping

## Sample Output

![Sample CSV Output](images/sample_output.png)

**Example data (60 books across 3 pages):**
- Price range: $1.65 - $61.56 at 24 Feb 11:04 am
- Real-time market pricing

## Key Implementation Details

### Pagination
AbeBooks uses `spo` (starting position offset) parameter:
- Page 1: No offset
- Page 2: `spo=20`
- Page 3: `spo=40`

Function handles this automatically.

### Dynamic Content
Uses Selenium instead of requests/BeautifulSoup because:
- AbeBooks serves different content to bots vs browsers
- JavaScript-rendered elements require full browser
- Selenium mimics real user behavior

## Limitations & Future Improvements

**Current limitations:**
- Scrapes ~20 books per page (AbeBooks default)
- Prices reflect moment of scraping (prices changing from website itself from time to time)
- Minor ordering inconsistencies in rare cases

**Potential enhancements:**
- Add filtering by price range, condition, or binding
- Implement headless mode for faster scraping
- Add error retry logic for network failures
- Scrape additional metadata (author, ISBN, condition)

## Lessons Learned

This project taught me:
- Real-world sites require Selenium for bot detection bypass
- URL parameters vary by site (AbeBooks uses `p` + `spo`)
- Data cleaning is essential (duplicates, price formatting)
- Defensive programming for missing/malformed data

## Legal Note

Built for educational/portfolio purposes. Respects rate limits with delays between requests. Not intended for commercial data resale.

## License

MIT
