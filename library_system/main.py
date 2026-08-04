from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from sqlalchemy import create_engine
from presentation.routes.book_routes import router as book_router
from presentation.routes.member_routes import router as member_router
from presentation.routes.transaction_routes import router as transaction_router

DATABASE_URL = "sqlite:///./library.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        from infrastructure.database import Base
        Base.metadata.create_all(bind=engine)
    except Exception:
        try:
            import sys
            import os
            sys.path.append(os.path.dirname(os.path.abspath(__file__)))
            from infrastructure.database import Base
            Base.metadata.create_all(bind=engine)
        except Exception:
            pass
    yield

app = FastAPI(title="Library Management System", lifespan=lifespan)

app.include_router(book_router)
app.include_router(member_router)
app.include_router(transaction_router)

@app.get("/")
def root():
    return FileResponse(Path(__file__).parent / "presentation" / "ui" / "index.html")
