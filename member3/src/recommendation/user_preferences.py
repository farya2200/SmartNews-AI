
class UserPreferences:

    def __init__(self):
        self.preferences = []

    def set_preferences(self, categories):
        """
        Save the user's selected news categories.
        """
        self.preferences = [
            category.strip()
            for category in categories
            if category and category.strip()
        ]

    def get_preferences(self):
        """
        Return the user's selected categories.
        """
        return self.preferences

    def add_preference(self, category):
        """
        Add a new category to user preferences.
        """
        if not category:
            return

        category = category.strip()

        if category and category not in self.preferences:
            self.preferences.append(category)

    def remove_preference(self, category):
        """
        Remove a category from user preferences.
        """
        if category in self.preferences:
            self.preferences.remove(category)

    def clear_preferences(self):
        """
        Remove all saved user preferences.
        """
        self.preferences.clear()
