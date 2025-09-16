from pydantic import BaseModel
from datetime import datetime


class QuoteModel(BaseModel):
    """
    Model representing a quote with metadata
    """

    author: str
    """Author of the quote"""

    quote: str
    """The actual quote text"""

    tags: list[str]
    """List of tags associated with the quote"""

    date_added: datetime
    """Timestamp when the quote was added"""
