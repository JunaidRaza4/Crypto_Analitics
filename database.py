import psycopg2
from psycopg2 import pool
import os
from dotenv import load_dotenv

load_dotenv()

DB_NAME = "crypto_db"
DB_USER = "postgres"   # اگر آپ نے دوسرا یوزر نہیں بنایا تو یہی رہے گا
DB_PASSWORD = "jraza@900"   # اپنا پاسورڈ یہاں لکھیں
DB_HOST = "localhost"
DB_PORT = "5432"

class Database:
    def __init__(self):
        try:
            self.connection_pool = psycopg2.pool.SimpleConnectionPool(
                1, 20,
                database=DB_NAME,
                user=DB_USER,
                password=DB_PASSWORD,
                host=DB_HOST,
                port=DB_PORT
            )
            print("Database connection pool created successfully")
            self.create_table()
        except Exception as e:
            print(f"Error creating connection pool: {e}")
    
    def create_table(self):
        conn = self.connection_pool.getconn()
        cur = conn.cursor()
        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS crypto_market (
            id SERIAL PRIMARY KEY,
            coin_id TEXT,
            symbol TEXT,
            name TEXT,
            current_price FLOAT,
            market_cap BIGINT,
            total_volume BIGINT,
            price_change_24h FLOAT,
            market_cap_rank INTEGER,
            volatility_score FLOAT,
            extracted_at TIMESTAMP
        );
        
        CREATE INDEX IF NOT EXISTS idx_coin_id ON crypto_market(coin_id);
        CREATE INDEX IF NOT EXISTS idx_extracted_at ON crypto_market(extracted_at);
        """
        
        cur.execute(create_table_query)
        conn.commit()
        cur.close()
        self.connection_pool.putconn(conn)
        print("Table created successfully")
    
    def get_connection(self):
        return self.connection_pool.getconn()
    
    def return_connection(self, conn):
        self.connection_pool.putconn(conn)

db = Database()