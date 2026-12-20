
# 1. Import libraries
from pathlib import Path
from sqlalchemy import create_engine, text

# 2. Define project root
BASE_DIR = Path(__file__).resolve().parent.parent

# 3. Database location
DB_PATH = BASE_DIR / "data" / "processed" / "sweden_ai_adoption.db"

# 4. Create directory if it doesn't exist
DB_PATH.parent.mkdir(parents=True, exist_ok=True)

# 5. Create SQLAlchemy engine
engine = create_engine(
    f"sqlite:///{DB_PATH}",
    echo=True
)

# 6. Test database connection
with engine.connect() as connection:
    result = connection.execute(text("SELECT 1"))
    print("Database connection:", result.scalar())

print("Database created successfully!")
print("Location:", DB_PATH)
