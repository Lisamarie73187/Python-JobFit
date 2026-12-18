import sqlite3
from typing import Annotated

from fastapi import Depends

from app.services.storage import get_db

# Use as a parameter type in a route: `conn: DbConn`
DbConn = Annotated[sqlite3.Connection, Depends(get_db)]
