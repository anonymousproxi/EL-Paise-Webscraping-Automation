import time
from threading import Thread
from bs4 import BeautifulSoup
from browser import create_driver
from parallel_scraper import scrape_single_article


def run_parallel_scraper():

    print("PARALLEL MODE ENABLED")

    driver = create_driver()
    driver.get("https://elpais.com/opinion/")
    time.sleep(5)

    # accept cookies for link collection
    try:
        driver.find_element("id", "didomi-notice-agree-button").click()
    except:
        pass

    time.sleep(3)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    links = []
    articles = soup.select("article h2 a")

    for a in articles[:5]:
        link = a["href"]
        if link.startswith("/"):
            link = "https://elpais.com" + link
        links.append(link)

    driver.quit()

    # parallel execution
    threads = []
    results = [None] * 5

    for i, link in enumerate(links):
        t = Thread(target=scrape_single_article, args=(link, i, results))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("All 5 threads finished")

    return results
