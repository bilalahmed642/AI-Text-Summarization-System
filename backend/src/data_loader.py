def load_articles(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    articles = text.split("\n\n")

    return articles