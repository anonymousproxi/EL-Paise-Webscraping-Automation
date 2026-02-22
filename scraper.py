import time
import os
import requests
from bs4 import BeautifulSoup
from browser import create_driver


def scrape_articles():

    print("Opening browser...")

    driver = create_driver()
    driver.get("https://elpais.com/opinion/")

    time.sleep(5)

    # Accept cookies (important or content hidden)
    try:
        driver.find_element("id", "didomi-notice-agree-button").click()
        print("Cookies accepted")
    except:
        print("No cookie popup")

    time.sleep(3)

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # Get first 5 article links
    links = []
    articles = soup.select("article h2 a")

    for a in articles[:5]:
        link = a["href"]
        if link.startswith("/"):
            link = "https://elpais.com" + link
        links.append(link)

    results = []

    # Visit each article
    for i, link in enumerate(links):

        print("\nOpening article:", link)

        driver.get(link)
        time.sleep(5)

        article = BeautifulSoup(driver.page_source, "html.parser")

        # -------- TITLE --------
        title = article.find("h1").text.strip()
        print("SPANISH TITLE:", title)

        # -------- CONTENT --------
        paragraphs = article.find_all("p")
        content = " ".join([p.text.strip() for p in paragraphs])
        print("Content captured")

        # -------- IMAGE EXTRACTION (REAL FIX) --------
        figure = article.find("figure")

        if figure:
            img_tag = figure.find("img")

            if img_tag and img_tag.get("srcset"):

                srcset = img_tag.get("srcset")

                # split responsive images
                sources = srcset.split(",")

                # take highest resolution (last one = 1200w)
                highest_quality_url = sources[-1].strip().split(" ")[0]

                print("Downloading image...")
                save_image(highest_quality_url, i)

            else:
                print("Image not found")

        else:
            print("No figure tag found")

        results.append((title, content))

    driver.quit()
    return results


# ---------------- IMAGE DOWNLOADER ----------------

def save_image(url, i):

    os.makedirs("images", exist_ok=True)

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/145.0 Safari/537.36",
        "Accept": "image/avif,image/webp,image/apng,image/*,*/*;q=0.8",
        "Referer": "https://elpais.com/",
        "Connection": "keep-alive"
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)

        if response.status_code == 200:
            filepath = f"images/article_{i}.jpg"

            with open(filepath, "wb") as f:
                f.write(response.content)

            print("Image saved:", filepath)

        else:
            print("Image blocked. Status:", response.status_code)

    except Exception as e:
        print("Image download failed:", e)