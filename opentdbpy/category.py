class Category(object):
    """
        Represents an OpenTDB category object.

        Parameters
        ----------
        - `dict` data: The internal data passed to create a new instance.
    """

    def __init__(self, data):
        self.id = data.get('id')
        self.name = data.get('name')

    def __str__(self):
        return self.name

    def __repr__(self):
        return f'Category({{id={self.id}, name="{self.name}"}})'
