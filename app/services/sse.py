from pydantic import BaseModel


def sse(event: str, data: BaseModel) -> str:
    """One server-sent event: a name line, a JSON data line, then a blank line."""
    return f"event: {event}\ndata: {data.model_dump_json()}\n\n"
