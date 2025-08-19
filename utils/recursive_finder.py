def find_item_by_title(category, title):
    if category.book and category.book.title == title:
        return category.book
    for sub in category.subcategories:
        result = find_item_by_title(sub, title)
        if result:
            return result
    return None
