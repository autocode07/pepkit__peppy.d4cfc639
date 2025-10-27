from collections.abc import MutableMapping


from collections.abc import MutableMapping


class SimpleAttMap(MutableMapping):
    """
    Simplified the AttrMap class, which enables storing key-value pairs in
    a dictionary-like structure.
    It allows assigning and accessing the values both through attributes and items.
    In most cases used as SuperClass.
    """

    def __init__(self):
        """TODO: Implement this function"""
        object.__setattr__(self, '_data', {})

    def __delitem__(self, key):
        """TODO: Implement this function"""
        del self._data[key]

    def __setitem__(self, item, value):
        """TODO: Implement this function"""
        self._data[item] = value

    def __getitem__(self, item):
        """TODO: Implement this function"""
        return self._data[item]

    def __iter__(self):
        """TODO: Implement this function"""
        return iter(self._data)

    def __len__(self):
        """TODO: Implement this function"""
        return len(self._data)

    def __contains__(self, key):
        """TODO: Implement this function"""
        return key in self._data

    def __delattr__(self, key):
        """TODO: Implement this function"""
        if key == '_data':
            object.__delattr__(self, key)
        else:
            del self._data[key]

    def __setattr__(self, item, value):
        """TODO: Implement this function"""
        if item == '_data':
            object.__setattr__(self, item, value)
        else:
            self._data[item] = value

    def __getattr__(self, item):
        """TODO: Implement this function"""
        try:
            return self._data[item]
        except KeyError:
            raise AttributeError(f"'{type(self).__name__}' object has no attribute '{item}'")
