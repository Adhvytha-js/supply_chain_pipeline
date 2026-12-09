import pandas as pd
from connect_mysql import get_connection

CSV_FILE = "DataCoSupplyChainDataset.csv"
TABLE = "dataco_orders"

# 1) Connect
conn = get_connection()
cursor = conn.cursor()
print("Connected to MySQL")

# 2) Read the CSV and clean column names
df = pd.read_csv(CSV_FILE, encoding="latin-1")
df.columns = (df.columns.str.strip().str.lower()
              .str.replace(r"[^a-z0-9]+", "_", regex=True).str.strip("_"))
print("Rows read:", len(df))

# 3) Create the table (choose a MySQL type for each column)
col_defs = []
for col, dtype in df.dtypes.items():
    if pd.api.types.is_integer_dtype(dtype):
        sql_type = "BIGINT"
    elif pd.api.types.is_float_dtype(dtype):
        sql_type = "DOUBLE"
    else:
        sql_type = "TEXT"
    col_defs.append(f"`{col}` {sql_type}")

cursor.execute(f"DROP TABLE IF EXISTS {TABLE}")
cursor.execute(f"CREATE TABLE {TABLE} ({', '.join(col_defs)})")
print("Table created")

# 4) Insert rows in batches (NaN -> NULL)
df = df.astype(object).where(df.notna(), None)
columns = ", ".join(f"`{c}`" for c in df.columns)
placeholders = ", ".join(["%s"] * len(df.columns))
insert_sql = f"INSERT INTO {TABLE} ({columns}) VALUES ({placeholders})"

rows = df.values.tolist()
batch = 5000
for i in range(0, len(rows), batch):
    cursor.executemany(insert_sql, rows[i:i + batch])
    conn.commit()
    print(f"Inserted {min(i + batch, len(rows))} / {len(rows)}")

# 5) Verify
cursor.execute(f"SELECT COUNT(*) FROM {TABLE}")
print("Rows in table:", cursor.fetchone()[0])

cursor.close()
conn.close()
