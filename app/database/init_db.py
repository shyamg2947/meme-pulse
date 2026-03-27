from app.database.session import Base, engine
from app.models import db_models

def init():
    Base.metadata.create_all(bind=engine)
    print("✅ Tables created successfully")

if __name__ == "__main__":
    init()
