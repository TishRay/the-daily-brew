import os
import psycopg
from flask import g
from psycopg.rows import dict_row

class DatabaseConnection:
    DEV_DATABASE_NAME = "daily_brew"
    TEST_DATABASE_NAME = "daily_brew_test"

    def __init__(self, test_mode=False):
        self.connection = None
        self.test_mode = test_mode

    def connect(self):
        if self.test_mode:
            database_url = f"postgresql://localhost/{self.TEST_DATABASE_NAME}"
        else:
            database_url = os.environ.get(
                "DATABASE_URL",
                f"postgresql://localhost/{self.DEV_DATABASE_NAME}"
            )

        try:
            self.connection = psycopg.connect(
                database_url,
                row_factory=dict_row
            )
        except psycopg.OperationalError:
            raise Exception(
                f"Could not connect to database "
                f"{self._database_name()}"
            )

    def seed(self, seed_file_path):
        self._check_connection()

        with open(seed_file_path, "r") as file:
            sql = file.read()

        with self.connection.cursor() as cursor:
            cursor.execute(sql)

        self.connection.commit()

    def execute(self, query, params=None):
        self._check_connection()

        with self.connection.cursor() as cursor:
            cursor.execute(query, params)
            if cursor.description is not None:
                result = cursor.fetchall()
            else:
                result = None

        self.connection.commit()
        return result

    def _database_name(self):
        if self.test_mode:
            return self.TEST_DATABASE_NAME
        return self.DEV_DATABASE_NAME

    def _check_connection(self):
        if self.connection is None:
            raise Exception(
                "Database connection not established. "
                "Call connect() first."
            )


def get_flask_database_connection(app):
    if "db_connection" not in g:
        test_mode = app.config.get("TESTING", False)

        connection = DatabaseConnection(test_mode=test_mode)
        connection.connect()

        g.db_connection = connection

    return g.db_connection
