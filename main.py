from translator import translate_articles
from nlp_analyzer import analyze_titles

# CHANGE THIS FLAG WHEN NEEDED
PARALLEL_MODE = False

print("STARTING BOT...")

# choose scraper
if PARALLEL_MODE:
    from parallel_scraper_handler import run_parallel_scraper
    articles = run_parallel_scraper()
else:
    from scraper import scrape_articles
    articles = scrape_articles()

# translate
translated_data = translate_articles(articles)

# NLP
english_titles = [row[1] for row in translated_data]
analyze_titles(english_titles)

print("PROCESS COMPLETED")
