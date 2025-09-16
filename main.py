from fastapi import FastAPI, Depends, Query, HTTPException, status
from typing import Optional

from pymongo.errors import PyMongoError

from main_app.services.quote import QuoteService
from main_app.tasks import parse_save_quotes
from main_app.core.depends import get_quote_service


app = FastAPI()

@app.post('/parse-quotes-task')
async def parse_quotes():
    """
        Trigger asynchronous task to parse and save quotes.

        Returns:
            Task ID for tracking the asynchronous operation.
    """
    task = parse_save_quotes.delay()
    return {"task_id": task.id}


@app.get('/quotes')
async def get_quotes(
        author: Optional[str] = Query(None),
        tag: Optional[str] = Query(None),
        quote_service: QuoteService = Depends(get_quote_service)
) -> dict:
    """
    Retrieve quotes with optional filtering by author and tag.

    Parameters:
        author (str, optional): Filter quotes by author name
        tag (str, optional): Filter quotes by tag
        quote_service (QuoteService): Service instance for quote operations

    Returns:
        List of quotes matching the filters or an empty list if no matches found.
    """
    try:
        result = await quote_service.list(author=author, tag=tag)

        if not result:
            return {
                "message": "No quotes found with given filters",
                "result": []
            }

        return {"result": result}

    except PyMongoError as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Server Error"
        )
