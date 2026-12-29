
import os
import clickhouse_connect
from dotenv import load_dotenv

load_dotenv()

client = clickhouse_connect.get_client(
    host="127.0.0.1",
    port=8123,
    username="default",
    password=os.getenv("CLICKHOUSE_PASSWORD"),
    database="cognistream"
)

print("ClickHouse connected successfully!")

result = client.query("SELECT currentDatabase()")
print("Connected Database:", result.result_rows[0][0])

client.close()
