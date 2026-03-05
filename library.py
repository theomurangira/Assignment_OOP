class Media:
    def __init__(self, title, identifier):
        self.title = title
        self.identifier = identifier
        self.is_available = True

    def check_out(self):
        #TODO: Implement check_out method to set is_available 
        # to False
        pass

    def return_item(self):
        #TODO: Implement return_item method to set 
        # is_available to True
        pass

class Book(Media):
    def __init__(self, title, identifier, author):
        # Hint: Use super() to initialize title and identifier
        super().__init__(title, identifier)
        self.author = author

    def __str__(self):
        # TODO 
        # Implement string representation to return
        # "Title by Author (ID: Identifier)"
        pass

class Library:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        #TODO: Implement add_item method to add 
        # a Media item to the library
        pass

    def find_by_id(self, identifier):
        #TODO: Implement find_by_id method to return the Media 
        # item with the matching identifier, 
        # or None if not found
        pass

    def get_available_items(self):
        #TODO: Implement get_available_items method to return 
        # a list of available Media items
        pass