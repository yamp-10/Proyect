class CategoryTreePrinter:
    def print_tree(self, category, level=0):
        print("  " * level + category.name)
        for sub in category.subcategories:
            self.print_tree(sub, level + 1)
