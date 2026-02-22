from scraper import scrape_articles
from translator import translate_articles
from nlp_analyzer import analyze_titles


print("STARTING BOT...")

# Step 1: Scrape
articles = scrape_articles()

# Step 2: Translate
translated_data = translate_articles(articles)

# Step 3: NLP analysis
english_titles = [row[1] for row in translated_data]
analyze_titles(english_titles)

# Step 4: Export to Excel


print("PROCESS COMPLETED")