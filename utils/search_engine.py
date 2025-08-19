class SearchEngine:
    def search(self, items, keyword):
        return [item for item in items if keyword.lower() in item.title.lower()]
