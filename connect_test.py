import psycopg2
import time

print("DBへの接続を試みます...")

# ここがポイント！ host='db' で隣のコンテナを指定しています
try:
    connection = psycopg2.connect(
        host="db",              # docker-compose.ymlで書いたサービス名
        user="postgres",
        password="password",
        dbname="postgres"
    )

    cursor = connection.cursor()
    cursor.execute("SELECT version();")
    record = cursor.fetchone()

    print(f"\n成功！DBから返事が来ました:\n{record}\n")

except Exception as error:
    print(f"\n失敗...: {error}")

finally:
    if 'connection' in locals() and connection:
        cursor.close()
        connection.close()
        print("DB接続を閉じました。")
