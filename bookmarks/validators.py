from django.conf import settings
from django.core import validators
from bookmarks import hoist_flags


class BookmarkURLValidator(validators.URLValidator):
    """
    Extends default Django URLValidator and cancels validation if it is disabled in settings.
    This allows to switch URL validation on/off dynamically which helps with testing
    """

    def __call__(self, value):
        if hoist_flags.is_enabled("ld_disable_url_validation"):
            return

        super().__call__(value)
