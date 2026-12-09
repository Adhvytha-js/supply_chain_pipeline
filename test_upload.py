import boto3
import pandas as pd
from connect_mysql import get_connection

BUCKET = "assignment-pipeline-2026"
ACCESS_KEY = "YOUR_ACCESS_KEY"
SECRET_KEY = "YOUR_SECRET_KEY"

conn = get_connection()
df = pd.read_sql("SELECT * FROM dataco_orders LIMIT 5", conn)
conn.close()

df["type"] = "TEST"   # marks the rows so we can delete them later
df.to_csv("test_batch.csv", index=False)

s3 = boto3.client("s3", region_name="ap-southeast-1",
                  aws_access_key_id=ACCESS_KEY,
                  aws_secret_access_key=SECRET_KEY)
s3.upload_file("test_batch.csv", BUCKET, "dataco_orders/test_batch.csv")
print("Uploaded test file")