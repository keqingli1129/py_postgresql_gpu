import psycopg2

# Replace these values with your actual database connection details
DB_HOST = 'localhost'
DB_PORT = '5432'
DB_NAME = 'postgres'
DB_USER = 'postgres'
DB_PASSWORD = 'postgres'

try:
    # Connect to PostgreSQL database
    connection = psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD
    )
    print('Connection to PostgreSQL successful!')

    # You can now use the connection to interact with the database
    # For example, create a cursor:
    cursor = connection.cursor()
    cursor.execute('SELECT version();')
    db_version = cursor.fetchone()
    print(f'Database version: {db_version}')

    # Close the cursor and connection
    cursor.close()
    connection.close()
    print('Connection closed.')

except Exception as e:
    print(f'Error connecting to PostgreSQL: {e}')
