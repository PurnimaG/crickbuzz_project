import os
from dotenv import load_dotenv
import psycopg2 
from psycopg2.extras import RealDictCursor
import streamlit as st

load_dotenv()

class DatabaseConnection:

    def __init__(self):
        self.db_type = os.getenv('DB_TYPE', 'postgresql')
        self.connection = None


    def getConnection(self):
        try:
            connection = psycopg2.connect(
                host="localhost",
                port=5432,
                dbname='cricbuzz_db',
                user='postgres',  # Fixed: should be string
                password='admin'  # Add your password
            )
            print("✅ Database connection successful!")
            return connection
        except psycopg2.Error as e:
            print(f"❌ Database connection failed: {e}")
            return None
    
    def test_connection(self):
        """Test database connection"""
        try:
            conn = self.getConnection()
            if conn:
                cursor = conn.cursor()
                cursor.execute("SELECT version();")
                db_version = cursor.fetchone()
                print(f"✅ PostgreSQL version: {db_version}")
                cursor.close()
                conn.close()
                return True
            return False
        except Exception as e:
            print(f"❌ Connection test failed: {e}")
            return False

# Test the connection
if __name__ == "__main__":
    db = DatabaseConnection()
    db.test_connection()