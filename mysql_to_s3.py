import csv

import boto3
from connect_mysql import get_connection

TABLE = "dataco_orders"
BUCKET = "assignment-pipeline-2026"          # <-- change this
S3_KEY = "dataco_orders/dataco_orders.csv"
REGION = "ap-southeast-1"            # Singapore
LOCAL_FILE = "dataco_orders.csv"

ACCESS_KEY = "YOUR_ACCESS_KEY"
SECRET_KEY = "YOUR_SECRET_KEY"

# 1) Fetch data from MySQL
conn = get_connection()
cursor = conn.cursor()
cursor.execute(f"SELECT * FROM {TABLE}")

# 2) Save it as a local CSV
count = 0
with open(LOCAL_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(cursor.column_names)
    while True:
        rows = cursor.fetchmany(5000)
        if not rows:
            break
        writer.writerows(rows)
        count += len(rows)
print("Rows exported:", count)

cursor.close()
conn.close()

# 3) Upload to S3
s3 = boto3.client(
    "s3",
    region_name=REGION,
    aws_access_key_id=ACCESS_KEY,
    aws_secret_access_key=SECRET_KEY,
)
s3.upload_file(LOCAL_FILE, BUCKET, S3_KEY)
print(f"Uploaded to s3://{BUCKET}/{S3_KEY}")