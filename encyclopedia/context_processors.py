# encyclopedia/context_processors.py
from . import util

def all_entries(request):
    """
    Provide a list of all entries for the sidebar.
    """
    return {
        "all_entries": util.list_entries()
    }
