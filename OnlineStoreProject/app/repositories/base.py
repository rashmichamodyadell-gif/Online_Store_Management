from app.database.connection import connection

class BaseRepository:
    def __init__(self):
        self.connection = connection
