import html
from html.parser import HTMLParser
from operator import attrgetter


def search(iterable, **attrs):
    """
        Uses arguments to filter out data from an iterable.

        Parameters
        ----------
        - `object` iterable: The object to iterate through.
        - `kwargs` attrs: The filter arguments.
    """

    if len(attrs) == 1:
        k, v = attrs.popitem()
        pred = attrgetter(k.replace('__', '.'))
        for elem in iterable:
            if pred(elem) == v:
                return elem
        return None

    converted = [
        (attrgetter(attr.replace('__', '.')), value)
        for attr, value in attrs.items()
    ]

    for elem in iterable:
        if all(pred(elem) == value for pred, value in converted):
            return elem
    return None


def unescape(obj):
    """
        Unescapes HTML encoded characters through nested iterating.

        Parameters
        ----------
        - `*` obj: The object to iterate through.
    """
    if isinstance(obj, int):
        return obj
    else:
        if isinstance(obj, str):
            return html.unescape(obj)
        else:
            if isinstance(obj, dict):
                for k, v in obj.items():
                    obj[k] = unescape(v)
            else:
                if isinstance(obj, list):
                    for i, v in enumerate(obj):
                        obj[i] = unescape(v)
    return obj
