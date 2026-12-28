from app import app
from database import db
import models
from sqlalchemy import inspect


def initialize_database():
    with app.app_context():
        db.create_all()
        user_columns = {
            column["name"]
            for column in inspect(db.engine).get_columns(models.User.__tablename__)
        }
        if "phone" not in user_columns:
            with db.engine.begin() as connection:
                connection.exec_driver_sql(
                    'ALTER TABLE "user" ADD COLUMN phone VARCHAR(32) NOT NULL DEFAULT \'\''
                )
            print("Farmer phone column added.")
        print("Database tables created successfully!")


if __name__ == "__main__":
    initialize_database()
    