# Import CSV into PostgreSQL Database including Data Cleaning

import psycopg2
from sqlalchemy import create_engine
import pandas as pd
import numpy as np
from datetime import datetime

# Initials
CSV_File = 'raw_transactions.csv'

# Database connection parameters
DB_HOST = 'localhost'
DB_PORT = 5432
DB_USER = 'postgres'
DB_PASSWORD = 'xxxx' # replace xxxx with your database password, if there is no password then just remove text xxxx from ''
DB_NAME = 'db_FinTransaction' # replace this with your database name
engine = create_engine('postgresql+psycopg2://'+ DB_USER +':'+ DB_PASSWORD +'@localhost:5432/' + DB_NAME)

def connect_db():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
        host=DB_HOST
    )

# Create CSV File
def create_sample_csv_data():
    """Create sample data and save as CSV to simulate downloading from a source"""
    np.random.seed(42)
    data = {
        'transaction_id': [f'TXN_{i:05d}' for i in range(1000)], # Transaction ID: TXN as initials followed by _ and then 5 digit number start frm 0 till 1000
        'customer_id': np.random.randint(1, 201, 1000), # Customer ID is random number starts from 1 to 201. Size is 1000 means 1000 customer id will be generated
        'product_name': np.random.choice(['Laptop', 'Phone', 'Tablet', 'Headphones', 'Mouse'], 1000),
        'price': np.round(np.random.uniform(10, 1000, 1000), 2),
        'quantity': np.random.randint(1, 6, 1000),
        'transaction_date': pd.date_range('2024-01-01', periods=1000, freq='h'), # Freq='h' means: Sets the step interval to 1 hour (spanning roughly 41.6 days, ending on 2024-02-11 15:00:00).
        'customer_email': [f'user{i}@email.com' if i % 10 != 0 else None for i in range(1000)]
    }
    df = pd.DataFrame(data)
    df.to_csv(CSV_File, index=False) # create raw_transactions.csv in parent directory
    print("Sample CSV file "+ CSV_File + "created!")
    return CSV_File

# Export csv data into dataframe. Here I have not used file as source of data upload into database as this is slow process
def extract_data_from_csv(csv_file_path):
    """Extract: Load data from CSV file (simulating download from external source)"""
    try:
        print(f"Extracting data from {csv_file_path}...")
        df = pd.read_csv(csv_file_path)
        print(f"Successfully extracted {len(df)} records")
        return df
    except FileNotFoundError:
        print(f"Error: {csv_file_path} not found. Creating sample data...")
        csv_file = create_sample_csv_data()
        return pd.read_csv(csv_file)

# Transform Data: Clean incorrect data points and remove the records which are not fit (i.e. without email ids)
def transform_data(df):
    print("Transforming data...")

    # Start with a copy to avoid modifying original
    df_clean = df.copy()

    # Remove records with missing emails (data quality)
    initial_count = len(df_clean)
    df_clean = df_clean.dropna(subset=['customer_email'])
    removed_count = initial_count - len(df_clean)
    print(f"Removed {removed_count} records with missing emails")

    # Calculate derived fields
    df_clean['total_amount'] = df_clean['price'] * df_clean['quantity']

    # Extract date components for better analysis
    df_clean['transaction_date'] = pd.to_datetime(df_clean['transaction_date'])
    df_clean['year'] = df_clean['transaction_date'].dt.year
    df_clean['month'] = df_clean['transaction_date'].dt.month
    df_clean['day_of_week'] = df_clean['transaction_date'].dt.day_name()

    # Create customer segments based on spending
    df_clean['customer_segment'] = pd.cut(df_clean['total_amount'],
                                          bins=[0, 50, 200, float('inf')],
                                          labels=['Low', 'Medium', 'High'])

    print(f"Transformation complete. {len(df_clean)} clean records ready")
    return df_clean

# Upload Method 1: upload each row from dataframe into database.
# Upload Method 2: Bulk upload i.e. direct upload of dataframe to database
# Note: Method 1 executes faster than Method 2. Both method will append the database with checking duplicate entry.
def load_data_to_PostgreSQL_db(df, table_name='transactions'):
    conn = connect_db()
    # create a cursor object
    # cursor object is used to interact with the database
    cur = conn.cursor()
    try:
        # create table with same headers as csv file. Headers sequence should by in sync with columns in dataframe i.e. "df_clean"
        cur.execute(f"CREATE TABLE IF NOT EXISTS {table_name}(transaction_id char(20), customer_id char(5), product_name varchar(30), price float, quantity int, transaction_date varchar(20), customer_email varchar(50), total_amount float, year int, month int, day_of_week varchar(10), customer_segment varchar(10)  )")

        # open the csv file using python standard file I/O
        # copy file into the table just created
        t_s1 = datetime.now()
        # Method 1
        for row in df.itertuples(index=False):
            cur.execute("INSERT INTO transactions (transaction_id, customer_id, product_name, price, quantity, transaction_date, customer_email, total_amount, year, month, day_of_week, customer_segment) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)", row)

        # Method 2
        #df.to_sql(name=table_name, con=engine, if_exists='append', index=False)

        conn.commit()
        # Close connection
        conn.close()
        print(f"Data successfully loaded to {DB_NAME} ")
        return None
    except Exception as e:
        print(f"Error loading data: {e}")
        return None

    finally:
        conn.close()

def run_etl_pipeline():
    print("Starting ETL Pipeline...")
    print("=" * 50)

    # Create CSV
    create_sample_csv_data()

    # Extract
    raw_data = extract_data_from_csv(CSV_File)
    print("Stage 1: raw data extracted!")

    # Transform
    transformed_data = transform_data(raw_data)
    print("Stage 2: Data Transformed!")

    # Load
    load_result = load_data_to_PostgreSQL_db(transformed_data)

    print("=" * 50)
    print("Stage 3: ETL Pipeline completed successfully!")

    return transformed_data

# Execution starts from here
if __name__ == '__main__':
    run_etl_pipeline()
