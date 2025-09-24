import sqlite3
import pandas as pd

def top_n_vip_customers(db_path, N):
    query = """
        SELECT c.CustomerId, c.FirstName || ' ' || c.LastName AS CustomerName,
               SUM(i.Total) AS TotalValue
        FROM Invoice i
        JOIN Customer c ON i.CustomerId = c.CustomerId
        GROUP BY c.CustomerId
        ORDER BY TotalValue DESC
        LIMIT ?;
    """
    try:
        with sqlite3.connect(db_path) as conn:
            df = pd.read_sql_query(query, conn, params=(N,))
        return df
    except sqlite3.Error as e:
        print("Error:", e)
        return None

if __name__ == "__main__":
    db_path = "../databases/Chinook_Sqlite.sqlite"
    top = int(input("Nhập số top khách hàng VIP cần xem: "))
    result = top_n_vip_customers(db_path, top)
    print("Danh sách top", top, "khách hàng VIP theo tổng Invoice value:")
    print(result)
