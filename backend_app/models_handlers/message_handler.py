from database_handlers.database_handler import *
from models.message import *
from utils.logger import *

db_handler = DatabaseHandler()

class MessageHandler:

    def get_messages(self) -> list[Message]:
        """
        Get all messages from database
        :return: A list of dicts containing all messages
        """
        logger.info(f"Getting all messages from database")
        query = "SELECT * FROM messages"
        result = db_handler.execute_query(query)
        return [Message(**row) for row in result]

