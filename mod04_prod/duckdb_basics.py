"""
DuckDB basics — warm up before implementing db.py in the Incident Analyzer.

DuckDB is an in-process analytical database — no server, just import and go.
It speaks full SQL and stores data either in-memory or in a file.
"""
import duckdb


def create_and_populate(conn: duckdb.DuckDBPyConnection) -> None:
    # TODO: CREATE TABLE products with columns: id INTEGER, name VARCHAR, price FLOAT
    # TODO: INSERT 3 rows: (1, 'Widget', 9.99), (2, 'Gadget', 49.99), (3, 'Doohickey', 4.99)
    pass


def query_expensive(conn: duckdb.DuckDBPyConnection, min_price: float) -> list:
    # TODO: SELECT * FROM products WHERE price > min_price and return fetchall()
    pass


if __name__ == "__main__":
    conn = duckdb.connect(":memory:")
    create_and_populate(conn)

    print("All products:")
    print(conn.execute("SELECT * FROM products").fetchall())
    # Expected: [(1, 'Widget', 9.99), (2, 'Gadget', 49.99), (3, 'Doohickey', 4.99)]

    print("\nProducts over $10:")
    print(query_expensive(conn, 10.0))
    # Expected: [(2, 'Gadget', 49.99)]

    print("\nCount by price bucket:")
    print(conn.execute("""
        SELECT CASE WHEN price < 10 THEN 'cheap' ELSE 'expensive' END AS bucket,
               COUNT(*) AS n
        FROM products GROUP BY bucket
    """).fetchall())
    # Expected: [('cheap', 2), ('expensive', 1)]  -- or similar order

    conn.close()
