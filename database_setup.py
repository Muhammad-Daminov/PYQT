import pymysql


DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': '1234', 
    'charset': 'utf8mb4'
}

def create_database_and_tables():
    connection = None
    try:
        connection = pymysql.connect(**DB_CONFIG)
        
        with connection.cursor() as cursor:
            
            print("⏳ Baza yaratilmoqda...")
            cursor.execute("DROP DATABASE IF EXISTS fintrac_db")
            cursor.execute("CREATE DATABASE fintrac_db")
            cursor.execute("USE fintrac_db")
            
           
            print("⏳ Jadval yaratilmoqda...")
            sql_table = """
            CREATE TABLE finance_records (
                id INT AUTO_INCREMENT PRIMARY KEY,
                date_val DATE NOT NULL,
                payment_type VARCHAR(20) NOT NULL,
                op_type VARCHAR(20) NOT NULL,
                category VARCHAR(255),
                amount DECIMAL(15, 2) NOT NULL
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
            """
            cursor.execute(sql_table)
            
           
            print("⏳ Test ma'lumoti qo'shilmoqda...")
            sql_insert = """
            INSERT INTO finance_records (date_val, payment_type, op_type, category, amount)
            VALUES (CURDATE(), 'Karta', 'Kirim', 'Boshlangich test', 0.00)
            """
            cursor.execute(sql_insert)
            
        connection.commit()
        print("\n✅ TABRIKLAYMAN! Hammasi muvaffaqiyatli yakunlandi.")

    except Exception as e:
        print(f"\n❌ XATOLIK YUZ BERDI: {e}")
    
    finally:
        if connection:
            connection.close()

if __name__ == "__main__":
    create_database_and_tables()