from sqlalchemy import create_engine, inspect, text

# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------
# Format: mysql+pymysql://<username>:<password>@<host>:<port>/<database>
# We use 'pymysql' as the driver behind the scenes
DB_USER = "root"
DB_PASS = "strong_password"
DB_HOST = "localhost"
DB_PORT = "3307"
DB_NAME = "sakila"  # Change this to your target DB

connection_string = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

def show_database_info():
    print(f"🔌 Connecting via SQLAlchemy to: {DB_NAME}...\n")
    
    # 1. Create the Engine
    # The engine manages the connection pool and driver
    engine = create_engine(connection_string)

    try:
        # 2. Connect and execute raw SQL for version info
        with engine.connect() as conn:
            # We use text() to declare raw SQL safely
            result_version = conn.execute(text("SELECT VERSION()"))
            version = result_version.scalar()
            
            result_user = conn.execute(text("SELECT USER()"))
            current_user = result_user.scalar()

            print(f"✅ Connection Successful!")
            print(f"DBMS Version: {version}")
            print(f"Current User: {current_user}")
            print("-" * 30)

        # 3. Use the Inspector (The SQLAlchemy Magic)
        # Instead of writing "SHOW TABLES", we ask the inspector.
        # This makes the code portable to other databases.
        inspector = inspect(engine)
        tables = inspector.get_table_names()

        print(f"📂 Found {len(tables)} Tables in '{DB_NAME}':")
        for table in tables:
            # Get columns for each table to show detail
            columns = inspector.get_columns(table)
            col_names = [col['name'] for col in columns]
            print(f"  - 📄 {table} (Cols: {', '.join(col_names)})")

    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    show_database_info()