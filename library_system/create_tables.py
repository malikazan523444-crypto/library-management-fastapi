from infrastructure.database.connection import engine
from infrastructure.database.models import Base

Base.metadata.create_all(bind=engine)
print("Tables created successfully!")