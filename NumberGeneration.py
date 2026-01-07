import pymysql

connection=pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="Tiger",
    database="Bachpankart"
    )

cursor=connection.cursor()

allValueCnt=0
start = 9030000000
end=9040000000
cnt=0
batch=[]
batch_size=1000000
current_start = 9030000000

tableName = f"numbers_{current_start}"
cursor.execute(f"""
    CREATE TABLE IF NOT EXISTS {tableName} (
    phone BIGINT UNSIGNED PRIMARY KEY,

    isOnWhatsapp TINYINT(1) NOT NULL DEFAULT 2,
    status TINYINT(1) NOT NULL DEFAULT 0,

    messageid INT,
    send_date DATE DEFAULT (CURRENT_DATE),

    CONSTRAINT fk_messageid
        FOREIGN KEY (messageid)
        REFERENCES messages(id)
        ON DELETE SET NULL
        ON UPDATE CASCADE
);
""")
last_num=0
count=1

while start < end:
    current_end=current_start+batch_size
    for i in range(current_start, current_end):
        allValueCnt+=1
        batch.append((i,))
        cnt+=1
        if cnt == batch_size:
            insertQuery = f"INSERT INTO {tableName} (phone) VALUES (%s)"
            print(f"\n Inserting into table: {tableName} for batch{count}")
            count+=1
            cursor.executemany(insertQuery, batch)
            connection.commit()
            batch=[]
            cnt=0
            current_start=i+1
            start = current_start
            last_num=i

cursor.close()
connection.close()
exit()

print("\n Successfully inserted 1,00,00,000 numbers across 10 tables!")

print(f"All values stored are: {allValueCnt}")
print(f"Last num is, {last_num}")