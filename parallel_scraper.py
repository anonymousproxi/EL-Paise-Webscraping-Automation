# import time
# import os
# import requests
# from bs4 import BeautifulSoup
# from browser import create_driver

# def scrape_single_article(link, index, results):

#     print(f"[Thread {index}] Starting...")

#     driver = create_driver()
#     driver.get(link)

#     time.sleep(5)

#     soup = BeautifulSoup(driver.page_source, "html.parser")

#     # TITLE
#     title = soup.find("h1").text.strip()

#     # CONTENT
#     paragraphs = soup.find_all("p")
#     content = " ".join([p.text.strip() for p in paragraphs])

#     print(f"[Thread {index}] Title extracted")

#     # IMAGE
#     figure = soup.find("figure")
#     image_name = "N/A"

#     if figure:
#         img_tag = figure.find("img")

#         if img_tag and img_tag.get("srcset"):

#             srcset = img_tag.get("srcset")
#             highest = srcset.split(",")[-1].strip().split(" ")[0]

#             image_name = f"article_{index}.jpg"
#             save_image(highest, image_name)

#     driver.quit()

#     # store result
#     results[index] = (title, content, image_name)

#     print(f"[Thread {index}] Completed")
#     def save_image(url, filename):

#         os.makedirs("images", exist_ok=True)

#     headers = {
#         "User-Agent": "Mozilla/5.0",
#         "Referer": "https://elpais.com/"
#     }

#     try:
#         response = requests.get(url, headers=headers, timeout=30)

#         if response.status_code == 200:
#             with open(f"images/{filename}", "wb") as f:
#                 f.write(response.content)
#             print("Saved image:", filename)
#     except:
#         print("Image failed")   