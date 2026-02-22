from deep_translator import GoogleTranslator

def translate_articles(articles):

    translated_data = []

    for i, (title, content) in enumerate(articles):

        eng_title = GoogleTranslator(source='es', target='en').translate(title)

        # translate only first 500 chars (avoid API block)
        short_content = content[:500]
        eng_content = GoogleTranslator(source='es', target='en').translate(short_content)

        print("ENGLISH:", eng_title)

        translated_data.append((title, eng_title, short_content, eng_content, f"article_{i}.jpg"))

    return translated_data