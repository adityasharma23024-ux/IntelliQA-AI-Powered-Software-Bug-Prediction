"""Database initialization script"""
from app.database import Base, engine
from app.models import User, BugReport, Prediction, TestCase


def init_database():
    """Initialize database tables"""
    print("Creating database tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully!")


if __name__ == "__main__":
    init_database()
