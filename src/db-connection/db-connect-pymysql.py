import pymysql

# ---------------------------------------------------------
# CONFIGURATION
# ---------------------------------------------------------
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "strong_password",
    "port": 3307,
    "database": "sakila", # Change this to your target DB
    "cursorclass": pymysql.cursors.DictCursor # Returns rows as dictionaries, not tuples
}

def show_database_info():
    print(f"🔌 Connecting via PyMySQL to: {DB_CONFIG['database']}...\n")

    connection = None
    try:
        # 1. Establish the raw connection
        connection = pymysql.connect(**DB_CONFIG)
        
        # 2. Create a cursor to execute commands
        with connection.cursor() as cursor:
            
            # Get Version
            cursor.execute("SELECT VERSION() as v")
            version = cursor.fetchone()['v']
            
            # Get Current DB Name (sanity check)
            cursor.execute("SELECT DATABASE() as db")
            current_db = cursor.fetchone()['db']

            print(f"✅ Connection Successful!")
            print(f"DBMS Version: {version}")
            print(f"Connected to: {current_db}")
            print("-" * 30)

            # 3. Get Tables (Raw MySQL Syntax)
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            
            print(f"📂 Found {len(tables)} Tables:")
            
            # The key in the result dict is usually 'Tables_in_<dbname>'
            # We iterate dynamically to handle the key name
            for row in tables:
                # Get the first value from the dictionary (the table name)
                table_name = next(iter(row.values()))
                
                # Let's count rows in each table just to be fancy
                # Note: This is efficient for small tables, be careful with massive ones
                cursor.execute(f"SELECT COUNT(*) as count FROM {table_name}")
                count = cursor.fetchone()['count']
                
                print(f"  - 📄 {table_name} ({count} rows)")

    except pymysql.MySQLError as e:
        print(f"❌ MySQL Error: {e}")
    except Exception as e:
        print(f"❌ General Error: {e}")
    finally:
        # 4. CRITICAL: Manually close the connection
        if connection:
            connection.close()
            print("\n🔒 Connection closed.")

if __name__ == "__main__":
    show_database_info()